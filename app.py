"""
DocuChat AI — Main Application
Upload documents and ask questions. Answers come only from your documents.
"""

import streamlit as st
from ui_components import (
    inject_custom_css,
    render_header,
    render_welcome,
    render_source_citations,
    render_status,
    render_document_list,
    render_stats,
    render_divider,
    get_file_extensions,
)
from document_processor import DocumentProcessor
from rag_engine import RAGEngine


# ── Page Config ─────────────────────────────────────────────────
st.set_page_config(
    page_title="DocuChat AI",
    page_icon="📄",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ── Session State ───────────────────────────────────────────────
if "messages" not in st.session_state:
    st.session_state.messages = []
if "rag_engine" not in st.session_state:
    st.session_state.rag_engine = None
if "processor" not in st.session_state:
    st.session_state.processor = DocumentProcessor()
if "uploaded_names" not in st.session_state:
    st.session_state.uploaded_names = []
if "ready" not in st.session_state:
    st.session_state.ready = False
if "total_chunks" not in st.session_state:
    st.session_state.total_chunks = 0


def get_rag():
    if st.session_state.rag_engine is None:
        st.session_state.rag_engine = RAGEngine()
    return st.session_state.rag_engine


def reset_all():
    st.session_state.messages = []
    st.session_state.uploaded_names = []
    st.session_state.ready = False
    st.session_state.total_chunks = 0
    if st.session_state.rag_engine:
        st.session_state.rag_engine.clear_all()
        st.session_state.rag_engine = None


# ── CSS ─────────────────────────────────────────────────────────
inject_custom_css()

# ── Sidebar ─────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("## 📄 DocuChat AI")
    render_divider()

    st.markdown("### 📤 Upload Documents")
    st.caption("PDF, Word, Excel, CSV, TXT")

    uploaded_files = st.file_uploader(
        "Upload files",
        type=[ext.lstrip(".") for ext in get_file_extensions()],
        accept_multiple_files=True,
        label_visibility="collapsed",
    )

    # Process button
    if uploaded_files:
        new_names = [f.name for f in uploaded_files]
        files_changed = set(new_names) != set(st.session_state.uploaded_names)

        if files_changed or not st.session_state.ready:
            if st.button("🚀 Process Documents", use_container_width=True):
                progress = st.progress(0, text="Processing...")
                rag = get_rag()
                all_chunks, errors = [], []

                for i, file in enumerate(uploaded_files):
                    progress.progress(i / len(uploaded_files), text=f"Processing: {file.name}...")
                    try:
                        all_chunks.extend(st.session_state.processor.process_file(file))
                    except Exception as e:
                        errors.append(f"{file.name}: {e}")

                if all_chunks:
                    progress.progress(0.9, text="Building index...")
                    try:
                        rag.build_vector_store(all_chunks)
                        st.session_state.uploaded_names = new_names
                        st.session_state.ready = True
                        st.session_state.total_chunks = len(all_chunks)
                        st.session_state.messages = []
                        progress.progress(1.0, text="Done!")
                    except Exception as e:
                        progress.empty()
                        st.error(f"Failed to build index: {e}")

                for err in errors:
                    st.warning(err)

                if st.session_state.ready:
                    st.rerun()

    # Show loaded docs
    if st.session_state.uploaded_names:
        render_divider()
        st.markdown("### 📚 Loaded Documents")
        render_document_list(st.session_state.uploaded_names)
        render_stats(len(st.session_state.uploaded_names), st.session_state.total_chunks)

    # Action buttons
    if st.session_state.ready:
        render_divider()
        col1, col2 = st.columns(2)
        with col1:
            if st.button("🗑️ Clear Chat", use_container_width=True):
                st.session_state.messages = []
                st.rerun()
        with col2:
            if st.button("🔄 Reset All", use_container_width=True, key="reset1"):
                reset_all()
                st.rerun()
    elif uploaded_files:
        render_divider()
        if st.button("🔄 Reset All", use_container_width=True, key="reset2"):
            reset_all()
            st.rerun()

    render_divider()
    st.caption("Built with LangChain & Streamlit")


# ── Main Content ────────────────────────────────────────────────
render_header()

if not st.session_state.ready:
    render_welcome()
    if not uploaded_files:
        render_status("👈 <strong>Upload documents</strong> in the sidebar to get started!", "info")
    else:
        render_status("📤 Files selected! Click <strong>🚀 Process Documents</strong> in the sidebar.", "warning")
else:
    # Chat history
    for msg in st.session_state.messages:
        with st.chat_message(msg["role"], avatar="👤" if msg["role"] == "user" else "🤖"):
            st.markdown(msg["content"])
            if msg["role"] == "assistant" and msg.get("sources"):
                render_source_citations(msg["sources"])

    # Chat input
    if prompt := st.chat_input("Ask a question about your documents..."):
        st.session_state.messages.append({"role": "user", "content": prompt})

        with st.chat_message("user", avatar="👤"):
            st.markdown(prompt)

        with st.chat_message("assistant", avatar="🤖"):
            with st.spinner("Analyzing documents..."):
                answer, sources = get_rag().ask(prompt)
            st.markdown(answer)
            if sources:
                render_source_citations(sources)

        st.session_state.messages.append({
            "role": "assistant",
            "content": answer,
            "sources": sources,
        })
