"""
Document Processor — Loads, parses, and chunks documents.
Supports: PDF, Word, Excel, CSV, TXT.
"""

import os
import tempfile
from typing import List

import pandas as pd
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.documents import Document

from config import CHUNK_SIZE, CHUNK_OVERLAP, SUPPORTED_EXTENSIONS


class DocumentProcessor:
    """Processes uploaded documents into LangChain Document chunks."""

    def __init__(self):
        self.splitter = RecursiveCharacterTextSplitter(
            chunk_size=CHUNK_SIZE,
            chunk_overlap=CHUNK_OVERLAP,
            length_function=len,
            separators=["\n\n", "\n", ". ", " ", ""],
        )

    def process_file(self, uploaded_file) -> List[Document]:
        """Process a single uploaded file into chunks."""
        filename = uploaded_file.name
        ext = os.path.splitext(filename)[1].lower()

        if ext not in SUPPORTED_EXTENSIONS:
            raise ValueError(f"Unsupported file type: {ext}")

        # Save to temp file
        with tempfile.NamedTemporaryFile(delete=False, suffix=ext) as tmp:
            tmp.write(uploaded_file.getbuffer())
            tmp_path = tmp.name

        try:
            if ext == ".pdf":
                text = self._load_pdf(tmp_path)
            elif ext in (".docx", ".doc"):
                text = self._load_word(tmp_path)
            elif ext in (".xlsx", ".xls"):
                text = self._load_excel(tmp_path)
            elif ext == ".csv":
                text = self._load_csv(tmp_path)
            else:
                text = self._load_text(tmp_path)

            if not text or not text.strip():
                raise ValueError(f"No text extracted from '{filename}'.")

            doc = Document(
                page_content=text,
                metadata={"source": filename, "file_type": SUPPORTED_EXTENSIONS.get(ext, "Unknown")},
            )

            chunks = self.splitter.split_documents([doc])
            for i, chunk in enumerate(chunks):
                chunk.metadata["chunk_index"] = i
                chunk.metadata["total_chunks"] = len(chunks)

            return chunks
        finally:
            try:
                os.unlink(tmp_path)
            except OSError:
                pass

    def process_multiple_files(self, uploaded_files) -> tuple:
        """Process multiple files. Returns (chunks, errors)."""
        all_chunks, errors = [], []
        for f in uploaded_files:
            try:
                all_chunks.extend(self.process_file(f))
            except Exception as e:
                errors.append(f"{f.name}: {str(e)}")
        return all_chunks, errors

    # ── Loaders ──────────────────────────────────────────────────

    def _load_pdf(self, path: str) -> str:
        from pypdf import PdfReader
        reader = PdfReader(path)
        pages = []
        for i, page in enumerate(reader.pages):
            t = page.extract_text()
            if t:
                pages.append(f"[Page {i+1}]\n{t}")
        return "\n\n".join(pages)

    def _load_word(self, path: str) -> str:
        import docx2txt
        return docx2txt.process(path) or ""

    def _load_excel(self, path: str) -> str:
        sections = []
        xls = pd.ExcelFile(path)
        for sheet in xls.sheet_names:
            df = pd.read_excel(path, sheet_name=sheet)
            if df.empty:
                continue
            section = f"Sheet: {sheet}\n{'='*40}\n"
            section += f"Columns: {', '.join(str(c) for c in df.columns)}\n\n"
            for idx, row in df.iterrows():
                row_text = " | ".join(
                    f"{col}: {val}" for col, val in row.items()
                    if pd.notna(val) and str(val).strip()
                )
                if row_text:
                    section += f"Row {idx+1}: {row_text}\n"
            section += "\n" + df.to_markdown(index=False)
            sections.append(section)
        return "\n\n".join(sections)

    def _load_csv(self, path: str) -> str:
        df = pd.read_csv(path)
        if df.empty:
            return ""
        section = f"Columns: {', '.join(str(c) for c in df.columns)}\n\n"
        for idx, row in df.iterrows():
            row_text = " | ".join(
                f"{col}: {val}" for col, val in row.items()
                if pd.notna(val) and str(val).strip()
            )
            if row_text:
                section += f"Row {idx+1}: {row_text}\n"
        section += "\n" + df.to_markdown(index=False)
        return section

    def _load_text(self, path: str) -> str:
        for enc in ["utf-8", "utf-8-sig", "latin-1", "cp1252"]:
            try:
                with open(path, "r", encoding=enc) as f:
                    return f.read()
            except (UnicodeDecodeError, UnicodeError):
                continue
        with open(path, "rb") as f:
            return f.read().decode("utf-8", errors="replace")
