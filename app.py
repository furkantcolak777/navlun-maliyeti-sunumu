import streamlit as st
import fitz

st.set_page_config(
    page_title="Statistical Analysis of Freight Costs | Furkan Talha Çolak",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Beyaz Arka Plan, Tam Merkezlenmiş Slayt ve Açık Tema Kontrol Çubuğu
st.markdown("""
    <style>
        /* Streamlit üst barını ve alt rozeti gizle */
        header[data-testid="stHeader"] { display: none !important; }
        footer { display: none !important; }
        #MainMenu { display: none !important; }
        
        /* Sayfa arka planını temiz beyaz yap */
        .stApp {
            background-color: #ffffff !important;
        }
        .block-container {
            padding: 1.5rem 2rem 5.5rem 2rem !important;
            max-width: 100% !important;
        }

        /* Ana içerik bloğunu yatayda kesin olarak ortala */
        div[data-testid="stVerticalBlock"] {
            align-items: center !important;
        }

        /* Slayt görselini tam ekran yüksekliğine göre ortala ve çerçevele */
        [data-testid="stImage"] {
            display: flex !important;
            justify-content: center !important;
            margin: 0 auto !important;
        }
        [data-testid="stImage"] img {
            max-height: 82vh !important;
            width: auto !important;
            max-width: 94vw !important;
            object-fit: contain !important;
            border-radius: 12px !important;
            box-shadow: 0 12px 36px rgba(15, 23, 42, 0.12) !important;
            border: 1px solid #e2e8f0 !important;
        }

        /* Alt kontrol çubuğunu ekranın altına sabitle (Açık Tema Cam Kapsül) */
        div[data-testid="stHorizontalBlock"] {
            position: fixed !important;
            bottom: 16px !important;
            left: 50% !important;
            transform: translateX(-50%) !important;
            width: 460px !important;
            max-width: 92vw !important;
            background: rgba(255, 255, 255, 0.90) !important;
            backdrop-filter: blur(12px) !important;
            -webkit-backdrop-filter: blur(12px) !important;
            padding: 8px 14px !important;
            border-radius: 50px !important;
            border: 1px solid #cbd5e1 !important;
            box-shadow: 0 8px 25px rgba(15, 23, 42, 0.12) !important;
            z-index: 9999 !important;
            align-items: center !important;
        }

        /* Kapsül içindeki butonları açık temaya uyarla */
        div[data-testid="stHorizontalBlock"] button {
            border-radius: 30px !important;
            border: 1px solid #cbd5e1 !important;
            background: #f8fafc !important;
            color: #0f172a !important;
            font-weight: 600 !important;
            transition: all 0.2s ease !important;
        }
        div[data-testid="stHorizontalBlock"] button:hover:not(:disabled) {
            background: #e2e8f0 !important;
            border-color: #94a3b8 !important;
        }
        div[data-testid="stHorizontalBlock"] button:disabled {
            opacity: 0.4 !important;
        }

        /* Slayt seçici (Selectbox) açık tema uyumu */
        div[data-testid="stHorizontalBlock"] [data-baseweb="select"] > div {
            background-color: #f8fafc !important;
            color: #0f172a !important;
            border-color: #cbd5e1 !important;
            border-radius: 25px !important;
        }
        div[data-testid="stHorizontalBlock"] [data-baseweb="select"] span {
            color: #0f172a !important;
            font-weight: 600 !important;
        }
    </style>
""", unsafe_allow_html=True)

@st.cache_data
def load_slides(pdf_path):
    doc = fitz.open(pdf_path)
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
