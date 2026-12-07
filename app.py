import streamlit as st
import fitz

st.set_page_config(page_title="Statistical Analysis of Freight Costs", page_icon="📊", layout="wide")

# Üst boşluğu ideal seviyeye ayarlama
st.markdown("<style>.block-container { padding-top: 3rem; padding-bottom: 2rem; }</style>", unsafe_allow_html=True)

@st.cache_data
def load_slides(pdf_path):
    doc = fitz.open(pdf_path)
    return [page.get_pixmap(matrix=fitz.Matrix(2, 2)).tobytes("png") for page in doc]

slides = load_slides("sunum.pdf")
total_slides = len(slides)

if "slide_idx" not in st.session_state:
    st.session_state.slide_idx = 0

# 1. Önce Aktif Slaydı Göster
st.image(slides[st.session_state.slide_idx], use_container_width=True)

# 2. Kontrol Butonlarını Slaydın Altına Yerleştir
col1, col2, col3 = st.columns([1, 2, 1])

with col1:
    if st.button("⬅️ Önceki Slayt", use_container_width=True, disabled=(st.session_state.slide_idx == 0)):
        st.session_state.slide_idx -= 1
        st.rerun()

with col2:
    selected = st.selectbox(
        "Slayt",
        range(total_slides),
        index=st.session_state.slide_idx,
        format_func=lambda x: f"Slayt {x + 1} / {total_slides}",
        label_visibility="collapsed"
    )
    if selected != st.session_state.slide_idx:
        st.session_state.slide_idx = selected
        st.rerun()

with col3:
    if st.button("Sonraki Slayt ➡️", use_container_width=True, disabled=(st.session_state.slide_idx == total_slides - 1)):
        st.session_state.slide_idx += 1
        st.rerun()
