import streamlit as st
import fitz

st.set_page_config(
    page_title="Statistical Analysis of Freight Costs | Furkan Talha Çolak",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Modern Sunum Sahnesi ve Yüzen Kontrol Çubuğu Tasarımı
st.markdown("""
    <style>
        /* Streamlit üst barını ve alt rozeti gizle */
        header[data-testid="stHeader"] { display: none !important; }
        footer { display: none !important; }
        #MainMenu { display: none !important; }
        
        /* Sayfa arka planı ve boşluk sıfırlama */
        .stApp {
            background: radial-gradient(circle at center, #1a1d24 0%, #0d0f12 100%);
        }
        .block-container {
            padding: 1.2rem 2rem 5.5rem 2rem !important;
            max-width: 100% !important;
        }

        /* Slayt görselini tam ekran yüksekliğine göre ortala ve gölgelendir */
        [data-testid="stImage"] {
            display: flex !important;
            justify-content: center !important;
            align-items: center !important;
            width: 100% !important;
        }
        [data-testid="stImage"] > div {
            display: flex !important;
            justify-content: center !important;
            width: 100% !important;
        }
        [data-testid="stImage"] img {
            max-height: 83vh !important;
            width: auto !important;
            max-width: 95vw !important;
            object-fit: contain !important;
            border-radius: 10px !important;
            box-shadow: 0 20px 50px rgba(0, 0, 0, 0.75) !important;
            border: 1px solid rgba(255, 255, 255, 0.08) !important;
        }

        /* Alt kontrol çubuğunu ekranın altına sabitle (Yüzen Cam Kapsül) */
        div[data-testid="stHorizontalBlock"] {
            position: fixed !important;
            bottom: 16px !important;
            left: 50% !important;
            transform: translateX(-50%) !important;
            width: 460px !important;
            max-width: 92vw !important;
            background: rgba(24, 27, 34, 0.82) !important;
            backdrop-filter: blur(12px) !important;
            -webkit-backdrop-filter: blur(12px) !important;
            padding: 8px 14px !important;
            border-radius: 50px !important;
            border: 1px solid rgba(255, 255, 255, 0.14) !important;
            box-shadow: 0 10px 30px rgba(0, 0, 0, 0.6) !important;
            z-index: 9999 !important;
            align-items: center !important;
        }

        /* Kapsül içindeki butonları sadeleştir */
        div[data-testid="stHorizontalBlock"] button {
            border-radius: 30px !important;
            border: 1px solid rgba(255, 255, 255, 0.1) !important;
            background: rgba(255, 255, 255, 0.06) !important;
            color: #f1f5f9 !important;
            font-weight: 500 !important;
            transition: all 0.2s ease !important;
        }
        div[data-testid="stHorizontalBlock"] button:hover:not(:disabled) {
            background: rgba(59, 130, 246, 0.35) !important;
            border-color: rgba(59, 130, 246, 0.6) !important;
        }
    </style>
""", unsafe_allow_html=True)

@st.cache_data
def load_slides(pdf_path):
    doc = fitz.open(pdf_path)
    # 2.5x çözünürlük ile tablo ve yazılar kristal netliğinde görünür
    return [page.get_pixmap(matrix=fitz.Matrix(2.5, 2.5)).tobytes("png") for page in doc]

slides = load_slides("sunum.pdf")
total_slides = len(slides)

if "slide_idx" not in st.session_state:
    st.session_state.slide_idx = 0

# Ana Slayt Sahnesi
st.image(slides[st.session_state.slide_idx])

# Yüzen Kontrol Kapsülü
col1, col2, col3 = st.columns([1, 1.4, 1])

with col1:
    if st.button("◀ Geri", use_container_width=True, disabled=(st.session_state.slide_idx == 0)):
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
    if st.button("İleri ▶", use_container_width=True, disabled=(st.session_state.slide_idx == total_slides - 1)):
        st.session_state.slide_idx += 1
        st.rerun()
