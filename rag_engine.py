"""
RAG Engine — Retrieval-Augmented Generation pipeline.
Uses NVIDIA NIM for both embeddings and LLM.
"""

from typing import List, Tuple
from openai import OpenAI
from langchain_openai import ChatOpenAI
from langchain_community.vectorstores import FAISS
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.documents import Document
from langchain_core.embeddings import Embeddings
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough

from config import BASE_URL, API_KEY, MODEL_NAME, EMBEDDING_MODEL, RETRIEVAL_K


# ── Prompt ──────────────────────────────────────────────────────

SYSTEM_PROMPT = """You are DocuChat AI, an intelligent document assistant. Answer questions based ONLY on the provided context.

Rules:
1. Answer ONLY using the context below. Never make up information.
2. If the answer is NOT in the context, say: "I couldn't find this in the uploaded documents."
3. Cite the source document name when possible.
4. Be concise but thorough. Use bullet points for multi-part answers.

Context:
{context}

Question: {question}

Answer:"""

QA_PROMPT = ChatPromptTemplate.from_template(SYSTEM_PROMPT)


# ── NVIDIA Embeddings ───────────────────────────────────────────

class NvidiaEmbeddings(Embeddings):
    """
    NVIDIA NIM embedding wrapper.
    Handles the required 'input_type' parameter for asymmetric models.
    """

    _client: object = None
    _model: str = ""

    class Config:
        arbitrary_types_allowed = True

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self._client = OpenAI(base_url=BASE_URL, api_key=API_KEY)
        self._model = EMBEDDING_MODEL

    def _call_api(self, texts: List[str], input_type: str) -> List[List[float]]:
        """Call NVIDIA embedding API."""
        results = []
        for i in range(0, len(texts), 50):
            batch = texts[i : i + 50]
            resp = self._client.embeddings.create(
                input=batch,
                model=self._model,
                extra_body={"input_type": input_type, "truncate": "END"},
            )
            results.extend([d.embedding for d in resp.data])
        return results

    def embed_documents(self, texts: List[str]) -> List[List[float]]:
        return self._call_api(texts, "passage")

    def embed_query(self, text: str) -> List[float]:
        return self._call_api([text], "query")[0]


# ── RAG Engine ──────────────────────────────────────────────────

class RAGEngine:
    """Simple RAG: embed docs → FAISS index → retrieve → LLM answer."""

    def __init__(self):
        self.embeddings = NvidiaEmbeddings()
        self.vector_store = None
        self.retriever = None
        self.chain = None

    def build_vector_store(self, documents: List[Document]):
        """Build FAISS vector store from document chunks."""
        if not documents:
            raise ValueError("No documents provided.")

        self.vector_store = FAISS.from_documents(documents, self.embeddings)
        self._build_chain()

    def _format_docs(self, docs: List[Document]) -> str:
        parts = []
        for doc in docs:
            src = doc.metadata.get("source", "Unknown")
            parts.append(f"[Source: {src}]\n{doc.page_content}")
        return "\n\n---\n\n".join(parts)

    def _build_chain(self):
        """Build a single-call LCEL chain (fast — 1 LLM call per question)."""
        llm = ChatOpenAI(
            base_url=BASE_URL,
            api_key=API_KEY,
            model=MODEL_NAME,
            temperature=0.3,
            max_tokens=2048,
        )

        self.retriever = self.vector_store.as_retriever(
            search_type="similarity",
            search_kwargs={"k": RETRIEVAL_K},
        )

        self.chain = (
            {"context": self.retriever | self._format_docs, "question": RunnablePassthrough()}
            | QA_PROMPT
            | llm
            | StrOutputParser()
        )

    def ask(self, question: str) -> Tuple[str, List[Document]]:
        """Ask a question. Returns (answer, source_documents)."""
        if not self.chain or not self.retriever:
            return "Please upload documents first.", []

        try:
            sources = self.retriever.invoke(question)
            answer = self.chain.invoke(question)
            return answer, sources
        except Exception as e:
            msg = str(e)
            if "401" in msg or "403" in msg:
                return "Authentication error. Check API credentials.", []
            elif "429" in msg:
                return "Rate limit reached. Please wait a moment.", []
            else:
                return f"Error: {msg}", []

    def clear_all(self):
        self.vector_store = None
        self.retriever = None
        self.chain = None
