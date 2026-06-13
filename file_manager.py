import streamlit as st
from pathlib import Path
import os
from datetime import datetime

# ── Page config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="FileFlow",
    page_icon="🗂️",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Grotesk:wght@300;400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');

/* Base */
html, body, [class*="css"] {
    font-family: 'Space Grotesk', sans-serif;
}

/* App background */
.stApp {
    background: #0d0f14;
    color: #e8eaf0;
}

/* Hide streamlit chrome */
#MainMenu, footer, header { visibility: hidden; }

/* Hero banner */
.hero {
    background: linear-gradient(135deg, #1a1f2e 0%, #0d0f14 60%);
    border: 1px solid #2a2f42;
    border-radius: 16px;
    padding: 40px 36px 32px;
    margin-bottom: 32px;
    position: relative;
    overflow: hidden;
}
.hero::before {
    content: '';
    position: absolute;
    top: -60px; right: -60px;
    width: 220px; height: 220px;
    background: radial-gradient(circle, rgba(99,102,241,0.18) 0%, transparent 70%);
    border-radius: 50%;
}
.hero-tag {
    display: inline-block;
    background: rgba(99,102,241,0.15);
    color: #818cf8;
    font-size: 11px;
    font-weight: 600;
    letter-spacing: 2px;
    text-transform: uppercase;
    padding: 4px 12px;
    border-radius: 20px;
    border: 1px solid rgba(99,102,241,0.3);
    margin-bottom: 14px;
}
.hero h1 {
    font-size: 2.4rem;
    font-weight: 700;
    letter-spacing: -0.5px;
    color: #f0f1f8;
    margin: 0 0 8px 0;
    line-height: 1.15;
}
.hero h1 span { color: #818cf8; }
.hero p {
    color: #6b7280;
    font-size: 0.95rem;
    margin: 0;
    font-weight: 400;
}

/* Operation cards */
.op-grid {
    display: grid;
    grid-template-columns: repeat(4, 1fr);
    gap: 12px;
    margin-bottom: 28px;
}
.op-card {
    background: #12151f;
    border: 1px solid #1e2235;
    border-radius: 12px;
    padding: 18px 14px 16px;
    text-align: center;
    cursor: pointer;
    transition: all 0.2s ease;
}
.op-card:hover {
    border-color: #3d4263;
    background: #161a27;
}
.op-card.active {
    border-color: #6366f1;
    background: rgba(99,102,241,0.08);
}
.op-icon { font-size: 1.6rem; margin-bottom: 6px; }
.op-label {
    font-size: 0.75rem;
    font-weight: 600;
    letter-spacing: 0.5px;
    text-transform: uppercase;
    color: #9ca3af;
}
.op-card.active .op-label { color: #818cf8; }

/* Section card */
.section-card {
    background: #12151f;
    border: 1px solid #1e2235;
    border-radius: 14px;
    padding: 28px 28px 24px;
    margin-bottom: 20px;
}
.section-title {
    font-size: 0.7rem;
    font-weight: 700;
    letter-spacing: 2px;
    text-transform: uppercase;
    color: #6366f1;
    margin-bottom: 18px;
    display: flex;
    align-items: center;
    gap: 8px;
}
.section-title::after {
    content: '';
    flex: 1;
    height: 1px;
    background: #1e2235;
}

/* Result box */
.result-box {
    background: #0a0c12;
    border: 1px solid #1e2235;
    border-radius: 10px;
    padding: 18px 20px;
    font-family: 'JetBrains Mono', monospace;
    font-size: 0.85rem;
    color: #a5b4fc;
    white-space: pre-wrap;
    word-break: break-word;
    line-height: 1.7;
    max-height: 300px;
    overflow-y: auto;
    margin-top: 12px;
}

/* Status badge */
.badge-success {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: rgba(16,185,129,0.1);
    color: #34d399;
    border: 1px solid rgba(16,185,129,0.25);
    border-radius: 20px;
    padding: 5px 14px;
    font-size: 0.8rem;
    font-weight: 600;
    margin-top: 12px;
}
.badge-error {
    display: inline-flex;
    align-items: center;
    gap: 6px;
    background: rgba(239,68,68,0.1);
    color: #f87171;
    border: 1px solid rgba(239,68,68,0.25);
    border-radius: 20px;
    padding: 5px 14px;
    font-size: 0.8rem;
    font-weight: 600;
    margin-top: 12px;
}

/* File meta strip */
.file-meta {
    display: flex;
    gap: 20px;
    flex-wrap: wrap;
    background: #0a0c12;
    border: 1px solid #1e2235;
    border-radius: 10px;
    padding: 12px 18px;
    margin-top: 10px;
    font-size: 0.78rem;
    color: #6b7280;
}
.file-meta span { color: #e8eaf0; font-weight: 500; }

/* Streamlit widget overrides */
.stTextInput > div > div > input,
.stTextArea > div > div > textarea {
    background: #0a0c12 !important;
    border: 1px solid #2a2f42 !important;
    border-radius: 8px !important;
    color: #e8eaf0 !important;
    font-family: 'Space Grotesk', sans-serif !important;
    font-size: 0.9rem !important;
}
.stTextInput > div > div > input:focus,
.stTextArea > div > div > textarea:focus {
    border-color: #6366f1 !important;
    box-shadow: 0 0 0 2px rgba(99,102,241,0.15) !important;
}

.stButton > button {
    background: #6366f1 !important;
    color: #fff !important;
    border: none !important;
    border-radius: 8px !important;
    font-family: 'Space Grotesk', sans-serif !important;
    font-weight: 600 !important;
    font-size: 0.88rem !important;
    letter-spacing: 0.3px !important;
    padding: 10px 26px !important;
    transition: background 0.18s ease !important;
}
.stButton > button:hover {
    background: #4f52cc !important;
}

div[data-testid="stSelectbox"] > div > div {
    background: #0a0c12 !important;
    border: 1px solid #2a2f42 !important;
    border-radius: 8px !important;
    color: #e8eaf0 !important;
}

label, .stTextInput label, .stTextArea label, .stSelectbox label {
    color: #9ca3af !important;
    font-size: 0.8rem !important;
    font-weight: 500 !important;
    letter-spacing: 0.3px !important;
}

.stRadio label { color: #9ca3af !important; }
.stRadio div[role="radiogroup"] label { color: #e8eaf0 !important; }

/* Divider */
hr { border-color: #1e2235 !important; margin: 24px 0 !important; }

/* Scrollbar */
::-webkit-scrollbar { width: 5px; }
::-webkit-scrollbar-track { background: #0a0c12; }
::-webkit-scrollbar-thumb { background: #2a2f42; border-radius: 4px; }
</style>
""", unsafe_allow_html=True)

# ── Helpers ───────────────────────────────────────────────────────────────────
WORK_DIR = Path("fileflow_workspace")
WORK_DIR.mkdir(exist_ok=True)

def safe_path(name: str) -> Path:
    """Always resolve inside workspace to prevent path traversal."""
    return WORK_DIR / Path(name).name

def file_meta(path: Path) -> dict:
    stat = path.stat()
    return {
        "size": f"{stat.st_size:,} bytes",
        "modified": datetime.fromtimestamp(stat.st_mtime).strftime("%d %b %Y, %H:%M"),
        "created": datetime.fromtimestamp(stat.st_ctime).strftime("%d %b %Y, %H:%M"),
    }

def list_files() -> list[Path]:
    return sorted(WORK_DIR.glob("*.*"))

# ── State ─────────────────────────────────────────────────────────────────────
if "op" not in st.session_state:
    st.session_state.op = "Create"
if "feedback" not in st.session_state:
    st.session_state.feedback = None  # (type, message)

# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
  <div class="hero-tag">File Manager</div>
  <h1>File<span>Flow</span></h1>
  <p>Create, read, update, and delete files — clean and fast.</p>
</div>
""", unsafe_allow_html=True)

# ── Operation selector (radio styled as pill tabs) ────────────────────────────
ops = ["Create", "Read", "Update", "Delete"]
icons = {"Create": "✦", "Read": "◎", "Update": "⟳", "Delete": "⌫"}

selected = st.radio(
    "Operation",
    ops,
    index=ops.index(st.session_state.op),
    horizontal=True,
    label_visibility="collapsed",
)
st.session_state.op = selected
st.session_state.feedback = None   # clear feedback on tab change

# ── Workspace files sidebar strip ─────────────────────────────────────────────
all_files = list_files()
if all_files:
    st.markdown(f"""
    <div class="section-title">Workspace &nbsp;({len(all_files)} file{'s' if len(all_files)!=1 else ''})</div>
    """, unsafe_allow_html=True)
    cols = st.columns(min(len(all_files), 4))
    for i, f in enumerate(all_files):
        meta = file_meta(f)
        cols[i % 4].markdown(f"""
        <div style="background:#0a0c12;border:1px solid #1e2235;border-radius:10px;
                    padding:10px 12px;margin-bottom:8px;">
            <div style="font-size:0.78rem;font-weight:600;color:#e8eaf0;
                        white-space:nowrap;overflow:hidden;text-overflow:ellipsis;">
                📄 {f.name}
            </div>
            <div style="font-size:0.7rem;color:#6b7280;margin-top:3px;">{meta['size']}</div>
        </div>
        """, unsafe_allow_html=True)
    st.markdown("<br>", unsafe_allow_html=True)

# ── Panel ──────────────────────────────────────────────────────────────────────
st.markdown(f"""
<div class="section-title">{icons[selected]}&nbsp; {selected} File</div>
""", unsafe_allow_html=True)

# ── CREATE ────────────────────────────────────────────────────────────────────
if selected == "Create":
    fname = st.text_input("File name", placeholder="e.g.  notes.txt")
    content = st.text_area("File content", placeholder="Start typing...", height=160)

    if st.button("Create File"):
        if not fname.strip():
            st.session_state.feedback = ("error", "File name cannot be empty.")
        else:
            path = safe_path(fname.strip())
            if path.exists():
                st.session_state.feedback = ("error", f'"{path.name}" already exists in workspace.')
            else:
                path.write_text(content)
                meta = file_meta(path)
                st.session_state.feedback = ("success", f'"{path.name}" created — {meta["size"]}')

# ── READ ──────────────────────────────────────────────────────────────────────
elif selected == "Read":
    files = [f.name for f in all_files]
    if not files:
        st.info("No files in workspace yet. Create one first.")
    else:
        fname = st.selectbox("Choose a file", files)
        if st.button("Read File"):
            path = safe_path(fname)
            if not path.exists():
                st.session_state.feedback = ("error", "File not found.")
            else:
                content = path.read_text()
                meta = file_meta(path)
                st.markdown(f"""
                <div class="file-meta">
                    <div>Size&nbsp;&nbsp;<span>{meta['size']}</span></div>
                    <div>Modified&nbsp;&nbsp;<span>{meta['modified']}</span></div>
                    <div>Created&nbsp;&nbsp;<span>{meta['created']}</span></div>
                </div>
                """, unsafe_allow_html=True)
                st.markdown(
                    f'<div class="result-box">{content if content.strip() else "(empty file)"}</div>',
                    unsafe_allow_html=True,
                )
                st.session_state.feedback = None

# ── UPDATE ─────────────────────────────────────────────────────────────────────
elif selected == "Update":
    files = [f.name for f in all_files]
    if not files:
        st.info("No files in workspace yet. Create one first.")
    else:
        fname = st.selectbox("Choose a file", files)
        action = st.radio(
            "What to do",
            ["Rename", "Append content", "Overwrite content"],
            horizontal=True,
        )

        if action == "Rename":
            new_name = st.text_input("New file name", placeholder="e.g.  renamed.txt")
            if st.button("Rename File"):
                if not new_name.strip():
                    st.session_state.feedback = ("error", "New name cannot be empty.")
                else:
                    src = safe_path(fname)
                    dst = safe_path(new_name.strip())
                    if dst.exists():
                        st.session_state.feedback = ("error", f'"{dst.name}" already exists.')
                    else:
                        src.rename(dst)
                        st.session_state.feedback = ("success", f'Renamed to "{dst.name}" successfully.')
                        st.rerun()

        elif action == "Append content":
            extra = st.text_area("Content to append", height=120)
            if st.button("Append"):
                if not extra.strip():
                    st.session_state.feedback = ("error", "Nothing to append.")
                else:
                    path = safe_path(fname)
                    with open(path, "a") as f:
                        f.write("\n" + extra)
                    meta = file_meta(path)
                    st.session_state.feedback = ("success", f'Appended to "{fname}" — now {meta["size"]}')

        else:  # Overwrite
            new_content = st.text_area("New content (replaces everything)", height=140)
            if st.button("Overwrite File"):
                path = safe_path(fname)
                path.write_text(new_content)
                meta = file_meta(path)
                st.session_state.feedback = ("success", f'"{fname}" overwritten — {meta["size"]}')

# ── DELETE ─────────────────────────────────────────────────────────────────────
elif selected == "Delete":
    files = [f.name for f in all_files]
    if not files:
        st.info("No files in workspace yet.")
    else:
        fname = st.selectbox("Choose a file to delete", files)
        path = safe_path(fname)
        if path.exists():
            meta = file_meta(path)
            st.markdown(f"""
            <div class="file-meta">
                <div>Size&nbsp;&nbsp;<span>{meta['size']}</span></div>
                <div>Last modified&nbsp;&nbsp;<span>{meta['modified']}</span></div>
            </div>
            """, unsafe_allow_html=True)

        confirm = st.checkbox(f'Yes, permanently delete "{fname}"')
        if st.button("Delete File"):
            if not confirm:
                st.session_state.feedback = ("error", "Check the confirmation box first.")
            else:
                path = safe_path(fname)
                if not path.exists():
                    st.session_state.feedback = ("error", "File not found.")
                else:
                    path.unlink()
                    st.session_state.feedback = ("success", f'"{fname}" deleted.')
                    st.rerun()

# ── Feedback badge ─────────────────────────────────────────────────────────────
if st.session_state.feedback:
    kind, msg = st.session_state.feedback
    if kind == "success":
        st.markdown(f'<div class="badge-success">✓ &nbsp;{msg}</div>', unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="badge-error">✕ &nbsp;{msg}</div>', unsafe_allow_html=True)

# ── Footer ─────────────────────────────────────────────────────────────────────
st.markdown("<br><br>", unsafe_allow_html=True)
st.markdown("""
<div style="text-align:center;color:#2a2f42;font-size:0.72rem;letter-spacing:1px;">
    FILEFLOW &nbsp;·&nbsp; Built with Streamlit
</div>
""", unsafe_allow_html=True)