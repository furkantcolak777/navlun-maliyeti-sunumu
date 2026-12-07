import streamlit as st
import fitz

st.set_page_config(
    page_title="Statistical Analysis of Freight Costs | Furkan Talha Çolak",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

css = '''
<style>
header[data-testid="stHeader"], footer, #MainMenu { display: none !important; }
.stApp { background-color: #ffffff !important; }
.block-container { padding: 0.6rem 1rem 4.2rem 1rem !important; max-width: 100% !important; }
div[data-testid="stVerticalBlock"] { align-items: center !important; }
[data-testid="stImage"] { display: flex !important; justify-content: center !important; margin: 0 auto !important; }
[data-testid="stImage"] img {
    max-height: 90vh !important;
    width: auto !important;
    max-width: 98vw !important;
    object-fit: contain !important;
    border-radius: 14px !important;
    box-shadow: 0 14px 40px rgba(0, 0, 0, 0.10) !important;
    border: 1px solid #e5e7eb !important;
}
div[data-testid="stHorizontalBlock"] {
    position: fixed !important;
    bottom: 12px !important;
    left: 50% !important;
    transform: translateX(-50%) !important;
    width: 340px !important;
    max-width: 90vw !important;
    background: rgba(0, 0, 0, 0.92) !important;
    backdrop-filter: blur(20px) saturate(180%) !important;
    -webkit-backdrop-filter: blur(20px) saturate(180%) !important;
    padding: 5px 8px !important;
    border-radius: 999px !important;
    border: 1px solid rgba(255, 255, 255, 0.16) !important;
    box-shadow: 0 12px 32px rgba(0, 0, 0, 0.35), inset 0 1px 0 rgba(255, 255, 255, 0.12) !important;
    z-index: 9999 !important;
    align-items: center !important;
    gap: 4px !important;
    transition: transform 0.25s cubic-bezier(0.25, 1, 0.5, 1) !important;
}
div[data-testid="stHorizontalBlock"]:hover {
    transform: translateX(-50%) scale(1.02) !important;
}
div[data-testid="stHorizontalBlock"] button {
    border-radius: 999px !important;
    border: none !important;
    background: rgba(255, 255, 255, 0.10) !important;
    color: #ffffff !important;
    font-family: -apple-system, BlinkMacSystemFont, "SF Pro Text", sans-serif !important;
    font-size: 13px !important;
    font-weight: 500 !important;
    min-height: 32px !important;
    height: 32px !important;
    padding: 0 10px !important;
    transition: background 0.2s ease, transform 0.15s ease !important;
}
div[data-testid="stHorizontalBlock"] button:hover:not(:disabled) {
    background: rgba(255, 255, 255, 0.22) !important;
    color: #ffffff !important;
}
div[data-testid="stHorizontalBlock"] button:active:not(:disabled) {
    transform: scale(0.95) !important;
}
div[data-testid="stHorizontalBlock"] button:disabled {
    background: transparent !important;
    color: rgba(255, 255, 255, 0.25) !important;
}
div[data-testid="stHorizontalBlock"] [data-baseweb="select"] > div {
    background-color: transparent !important;
    border: none !important;
    min-height: 32px !important;
    height: 32px !important;
    padding-left: 4px !important;
    padding-right: 4px !important;
    box-shadow: none !important;
}
div[data-testid="stHorizontalBlock"] [data-baseweb="select"] span {
    color: #f5f5f7 !important;
    font-family: -apple-system, BlinkMacSystemFont, "SF Pro Text", sans-serif !important;
    font-size: 13px !important;
    font-weight: 600 !important;
    letter-spacing: -0.01em !important;
}
div[data-testid="stHorizontalBlock"] [data-baseweb="select"] svg {
    fill: #a1a1aa !important;
}
</style>
'''
st.markdown(css, unsafe_allow_html=True)

@st.cache_data
def load_slides(pdf_path):
    doc = fitz.open(pdf_path)
    return [page.get_pixmap(matrix=fitz.Matrix(2.5, 2.5)).tobytes("png") for page in doc]

slides = load_slides("sunum.pdf")
total_slides = len(slides)

if "slide_idx" not in st.session_state:
    st.session_state.slide_idx = 0

st.image(slides[st.session_state.slide_idx])

col1, col2, col3 = st.columns([1, 1.15, 1])

with col1:
    if st.button("‹ Geri", use_container_width=True, disabled=(st.session_state.slide_idx == 0)):
        st.session_state.slide_idx -= 1
        st.rerun()

with col2:
    selected = st.selectbox(
        "Slayt Seç",
        range(total_slides),
        index=st.session_state.slide_idx,
        format_func=lambda x: f"{x + 1} / {total_slides}",
        label_visibility="collapsed"
    )
    if selected != st.session_state.slide_idx:
        st.session_state.slide_idx = selected
        st.rerun()

with col3:
    if st.button("İleri ›", use_container_width=True, disabled=(st.session_state.slide_idx == total_slides - 1)):
        st.session_state.slide_idx += 1
        st.rerun()
