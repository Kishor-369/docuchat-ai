"""
🎨 UI Components & Styling
============================
Premium Streamlit UI components with custom CSS.
Clean light theme with indigo accents and smooth animations.
"""

import streamlit as st
from config import SUPPORTED_EXTENSIONS


def inject_custom_css():
    """Inject premium custom CSS into the Streamlit app."""
    st.markdown("""
    <style>
    /* ============================================ */
    /*  Google Fonts Import                         */
    /* ============================================ */
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap');
    
    /* ============================================ */
    /*  Root Variables                               */
    /* ============================================ */
    :root {
        --bg-primary: #ffffff;
        --bg-secondary: #f8fafc;
        --bg-card: #ffffff;
        --bg-glass: rgba(248, 250, 252, 0.9);
        --border-light: #e2e8f0;
        --border-hover: #cbd5e1;
        --text-primary: #1e293b;
        --text-secondary: #475569;
        --text-muted: #94a3b8;
        --accent-indigo: #4f46e5;
        --accent-indigo-light: #6366f1;
        --accent-violet: #7c3aed;
        --accent-teal: #0d9488;
        --accent-emerald: #059669;
        --gradient-primary: linear-gradient(135deg, #4f46e5 0%, #7c3aed 100%);
        --gradient-accent: linear-gradient(135deg, #0d9488 0%, #4f46e5 100%);
        --gradient-warm: linear-gradient(135deg, #6366f1 0%, #a855f7 100%);
        --shadow-sm: 0 1px 3px rgba(0, 0, 0, 0.06);
        --shadow-md: 0 4px 12px rgba(0, 0, 0, 0.08);
        --shadow-glow: 0 0 20px rgba(79, 70, 229, 0.1);
        --radius-sm: 8px;
        --radius-md: 12px;
        --radius-lg: 16px;
        --radius-xl: 20px;
    }
    
    /* ============================================ */
    /*  Global Styles                                */
    /* ============================================ */
    .stApp {
        font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif !important;
    }
    
    /* Hide Streamlit's default header/footer */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* ============================================ */
    /*  Sidebar Styling                              */
    /* ============================================ */
    section[data-testid="stSidebar"] {
        background: linear-gradient(180deg, #f8fafc 0%, #f1f5f9 100%) !important;
        border-right: 1px solid var(--border-light) !important;
    }
    
    section[data-testid="stSidebar"] .stMarkdown h1,
    section[data-testid="stSidebar"] .stMarkdown h2,
    section[data-testid="stSidebar"] .stMarkdown h3 {
        background: var(--gradient-primary);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        font-weight: 700;
    }
    
    /* ============================================ */
    /*  Header Banner                                */
    /* ============================================ */
    .app-header {
        background: linear-gradient(135deg, rgba(79, 70, 229, 0.06) 0%, rgba(124, 58, 237, 0.06) 50%, rgba(13, 148, 136, 0.04) 100%);
        border: 1px solid var(--border-light);
        border-radius: var(--radius-xl);
        padding: 2rem 2.5rem;
        margin-bottom: 1.5rem;
        position: relative;
        overflow: hidden;
        box-shadow: var(--shadow-sm);
    }
    
    .app-header::before {
        content: '';
        position: absolute;
        top: 0;
        left: 0;
        right: 0;
        height: 3px;
        background: var(--gradient-primary);
    }
    
    .app-header h1 {
        font-family: 'Inter', sans-serif;
        font-size: 2.2rem;
        font-weight: 800;
        background: var(--gradient-primary);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin: 0 0 0.3rem 0;
        letter-spacing: -0.02em;
    }
    
    .app-header p {
        color: var(--text-secondary);
        font-size: 1rem;
        margin: 0;
        font-weight: 400;
    }
    
    /* ============================================ */
    /*  Source Citation Cards                         */
    /* ============================================ */
    .source-card {
        background: var(--bg-secondary);
        border: 1px solid var(--border-light);
        border-radius: var(--radius-md);
        padding: 0.8rem 1rem;
        margin: 0.4rem 0;
        font-size: 0.85rem;
        transition: all 0.2s ease;
    }
    
    .source-card:hover {
        border-color: rgba(79, 70, 229, 0.3);
        box-shadow: var(--shadow-sm);
    }
    
    .source-card .source-name {
        color: var(--accent-teal);
        font-weight: 600;
        font-size: 0.8rem;
    }
    
    .source-card .source-text {
        color: var(--text-secondary);
        margin-top: 0.3rem;
        font-size: 0.82rem;
        line-height: 1.5;
    }
    
    /* ============================================ */
    /*  Status Cards                                 */
    /* ============================================ */
    .status-card {
        background: var(--bg-secondary);
        border: 1px solid var(--border-light);
        border-radius: var(--radius-md);
        padding: 1rem 1.2rem;
        margin: 0.5rem 0;
    }
    
    .status-card.success {
        border-left: 3px solid var(--accent-emerald);
        background: rgba(5, 150, 105, 0.04);
    }
    
    .status-card.info {
        border-left: 3px solid var(--accent-indigo);
        background: rgba(79, 70, 229, 0.04);
    }
    
    .status-card.warning {
        border-left: 3px solid #f59e0b;
        background: rgba(245, 158, 11, 0.04);
    }
    
    .status-card.error {
        border-left: 3px solid #ef4444;
        background: rgba(239, 68, 68, 0.04);
    }
    
    /* ============================================ */
    /*  File Upload Area                             */
    /* ============================================ */
    section[data-testid="stFileUploader"] {
        border: 2px dashed rgba(79, 70, 229, 0.25) !important;
        border-radius: var(--radius-lg) !important;
        background: rgba(79, 70, 229, 0.02) !important;
        transition: all 0.3s ease !important;
    }
    
    section[data-testid="stFileUploader"]:hover {
        border-color: rgba(79, 70, 229, 0.45) !important;
        background: rgba(79, 70, 229, 0.04) !important;
    }
    
    /* ============================================ */
    /*  Buttons                                      */
    /* ============================================ */
    .stButton > button {
        background: var(--gradient-primary) !important;
        color: white !important;
        border: none !important;
        border-radius: var(--radius-md) !important;
        font-weight: 600 !important;
        font-family: 'Inter', sans-serif !important;
        padding: 0.5rem 1.5rem !important;
        transition: all 0.3s ease !important;
        letter-spacing: 0.01em !important;
        box-shadow: 0 2px 8px rgba(79, 70, 229, 0.25) !important;
    }
    
    .stButton > button:hover {
        transform: translateY(-1px) !important;
        box-shadow: 0 4px 16px rgba(79, 70, 229, 0.35) !important;
    }
    
    .stButton > button:active {
        transform: translateY(0) !important;
    }
    
    /* ============================================ */
    /*  Metrics / Stats                              */
    /* ============================================ */
    .stat-pill {
        display: inline-block;
        background: rgba(79, 70, 229, 0.08);
        border: 1px solid rgba(79, 70, 229, 0.15);
        border-radius: 20px;
        padding: 0.3rem 0.8rem;
        font-size: 0.78rem;
        color: var(--accent-indigo);
        font-weight: 500;
        margin: 0.2rem;
    }
    
    /* ============================================ */
    /*  Document List                                 */
    /* ============================================ */
    .doc-item {
        background: var(--bg-primary);
        border: 1px solid var(--border-light);
        border-radius: var(--radius-sm);
        padding: 0.6rem 0.8rem;
        margin: 0.3rem 0;
        display: flex;
        align-items: center;
        gap: 0.5rem;
        font-size: 0.85rem;
        color: var(--text-secondary);
        transition: all 0.2s ease;
    }
    
    .doc-item:hover {
        background: rgba(79, 70, 229, 0.03);
        border-color: rgba(79, 70, 229, 0.2);
    }
    
    .doc-icon {
        font-size: 1.1rem;
    }
    
    /* ============================================ */
    /*  Expander (Source Citations)                   */
    /* ============================================ */
    .streamlit-expanderHeader {
        background: var(--bg-secondary) !important;
        border: 1px solid var(--border-light) !important;
        border-radius: var(--radius-md) !important;
        font-size: 0.85rem !important;
        color: var(--text-secondary) !important;
    }
    
    /* ============================================ */
    /*  Chat Input                                   */
    /* ============================================ */
    .stChatInput > div {
        border: 1px solid var(--border-light) !important;
        border-radius: var(--radius-lg) !important;
        background: var(--bg-primary) !important;
        box-shadow: var(--shadow-sm) !important;
    }
    
    .stChatInput > div:focus-within {
        border-color: rgba(79, 70, 229, 0.5) !important;
        box-shadow: 0 0 0 3px rgba(79, 70, 229, 0.08) !important;
    }
    
    /* ============================================ */
    /*  Scrollbar                                    */
    /* ============================================ */
    ::-webkit-scrollbar {
        width: 6px;
        height: 6px;
    }
    ::-webkit-scrollbar-track {
        background: transparent;
    }
    ::-webkit-scrollbar-thumb {
        background: rgba(79, 70, 229, 0.2);
        border-radius: 3px;
    }
    ::-webkit-scrollbar-thumb:hover {
        background: rgba(79, 70, 229, 0.35);
    }
    
    /* ============================================ */
    /*  Welcome Screen                               */
    /* ============================================ */
    .welcome-container {
        text-align: center;
        padding: 3rem 2rem;
        animation: fadeIn 0.5s ease-out;
    }
    
    .welcome-container h2 {
        font-size: 1.8rem;
        font-weight: 700;
        background: var(--gradient-primary);
        -webkit-background-clip: text;
        -webkit-text-fill-color: transparent;
        background-clip: text;
        margin-bottom: 0.8rem;
    }
    
    .welcome-container p {
        color: var(--text-secondary);
        font-size: 1rem;
        max-width: 500px;
        margin: 0 auto 2rem auto;
        line-height: 1.6;
    }
    
    .feature-grid {
        display: grid;
        grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
        gap: 1rem;
        max-width: 700px;
        margin: 0 auto;
    }
    
    .feature-card {
        background: var(--bg-primary);
        border: 1px solid var(--border-light);
        border-radius: var(--radius-md);
        padding: 1.2rem;
        text-align: center;
        transition: all 0.3s ease;
        box-shadow: var(--shadow-sm);
    }
    
    .feature-card:hover {
        transform: translateY(-3px);
        border-color: rgba(79, 70, 229, 0.25);
        box-shadow: var(--shadow-md);
    }
    
    .feature-card .feature-icon {
        font-size: 2rem;
        margin-bottom: 0.5rem;
    }
    
    .feature-card .feature-title {
        font-weight: 600;
        color: var(--text-primary);
        font-size: 0.9rem;
        margin-bottom: 0.3rem;
    }
    
    .feature-card .feature-desc {
        color: var(--text-muted);
        font-size: 0.78rem;
        line-height: 1.4;
    }
    
    @keyframes fadeIn {
        from { opacity: 0; }
        to { opacity: 1; }
    }
    
    /* ============================================ */
    /*  Divider                                      */
    /* ============================================ */
    .gradient-divider {
        height: 1px;
        background: linear-gradient(90deg, transparent, var(--border-light), transparent);
        border: none;
        margin: 1.5rem 0;
    }
    </style>
    """, unsafe_allow_html=True)


# ── UI Helper Functions ──────────────────────────────────────────

def render_header():
    """Render the app header banner."""
    st.markdown("""
    <div class="app-header">
        <h1>📄 DocuChat AI</h1>
        <p>Upload your documents and ask anything — powered by AI</p>
    </div>
    """, unsafe_allow_html=True)


def render_welcome():
    """Render the welcome screen with feature cards."""
    st.markdown("""
    <div class="welcome-container">
        <h2>Welcome to DocuChat AI</h2>
        <p>Upload your documents in the sidebar to get started. I'll analyze them and answer your questions with precision.</p>
        
        <div class="feature-grid">
            <div class="feature-card">
                <div class="feature-icon">📄</div>
                <div class="feature-title">Multi-Format</div>
                <div class="feature-desc">PDF, Word, Excel, CSV, and TXT files supported</div>
            </div>
            <div class="feature-card">
                <div class="feature-icon">🧠</div>
                <div class="feature-title">AI-Powered</div>
                <div class="feature-desc">Advanced RAG pipeline with semantic search</div>
            </div>
            <div class="feature-card">
                <div class="feature-icon">📚</div>
                <div class="feature-title">Source Citations</div>
                <div class="feature-desc">Every answer includes references to source documents</div>
            </div>
            <div class="feature-card">
                <div class="feature-icon">💬</div>
                <div class="feature-title">Conversational</div>
                <div class="feature-desc">Multi-turn conversations with context awareness</div>
            </div>
        </div>
    </div>
    """, unsafe_allow_html=True)


def render_source_citations(sources):
    """Render source document citations in an expandable section."""
    if not sources:
        return
    
    with st.expander(f"📖 Source Citations ({len(sources)} references)", expanded=False):
        seen = set()
        for doc in sources:
            source_name = doc.metadata.get("source", "Unknown")
            chunk_idx = doc.metadata.get("chunk_index", "?")
            preview = doc.page_content[:200].replace("\n", " ")
            
            # De-duplicate
            key = f"{source_name}_{chunk_idx}"
            if key in seen:
                continue
            seen.add(key)
            
            st.markdown(f"""
            <div class="source-card">
                <div class="source-name">📄 {source_name} — Chunk #{chunk_idx}</div>
                <div class="source-text">{preview}...</div>
            </div>
            """, unsafe_allow_html=True)


def render_status(message: str, status_type: str = "info"):
    """Render a status card. status_type: info, success, warning, error"""
    st.markdown(f"""
    <div class="status-card {status_type}">
        {message}
    </div>
    """, unsafe_allow_html=True)


def render_document_list(filenames: list):
    """Render the list of uploaded documents in the sidebar."""
    icon_map = {
        ".pdf": "📕",
        ".docx": "📘", ".doc": "📘",
        ".xlsx": "📗", ".xls": "📗",
        ".csv": "📊",
        ".txt": "📝",
    }
    
    for name in filenames:
        ext = "." + name.rsplit(".", 1)[-1].lower() if "." in name else ""
        icon = icon_map.get(ext, "📄")
        st.markdown(f"""
        <div class="doc-item">
            <span class="doc-icon">{icon}</span>
            <span>{name}</span>
        </div>
        """, unsafe_allow_html=True)


def render_stats(num_docs: int, num_chunks: int):
    """Render document statistics pills."""
    st.markdown(f"""
    <div style="margin: 0.5rem 0;">
        <span class="stat-pill">📄 {num_docs} document{'s' if num_docs != 1 else ''}</span>
        <span class="stat-pill">🧩 {num_chunks} chunks</span>
    </div>
    """, unsafe_allow_html=True)


def render_divider():
    """Render a gradient divider."""
    st.markdown('<div class="gradient-divider"></div>', unsafe_allow_html=True)


def get_file_extensions():
    """Get list of supported file extensions for the file uploader."""
    return list(SUPPORTED_EXTENSIONS.keys())
