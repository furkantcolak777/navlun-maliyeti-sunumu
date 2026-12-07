import streamlit as st
import fitz

st.set_page_config(page_title="Statistical Analysis of Freight Costs", page_icon="📊", layout="wide")

# Görseli ekran yüksekliğine sığdır ve ortala, üst/alt boşlukları optimize et
st.markdown("""
    <style>
        .block-container {
            padding-top: 2.5rem;
            padding-bottom: 0.5rem;
        }
        [data-testid="stImage"] {
            display: flex;
            justify-content: center;
        }
        [data-testid="stImage"] img {
            max-height: 72vh;
            width: auto !important;
            max-width: 100%;
            object-fit: contain;
            border-radius: 6px;
        }
    </style>
""", unsafe_allow_html=True)

@st.cache_data
def load_slides(pdf_path):
    doc = fitz.open(pdf_path)
    return [page.get_pixmap(matrix=fitz.Matrix(2, 2)).tobytes("png") for page in doc]

slides = load_slides("sunum.pdf")
total_slides = len(slides)

if "slide_idx" not in st.session_state:
    st.session_state.slide_idx = 0

# Aktif Slayt
st.image(slides[st.session_state.slide_idx])

# Slaydın Altındaki Kontrol Paneli
_, col1, col2, col3, _ = st.columns([1.5, 1.2, 1.6, 1.2, 1.5])

with col1:
    if st.button("⬅️ Önceki", use_container_width=True, disabled=(st.session_state.slide_idx == 0)):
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
    if st.button("Sonraki ➡️", use_container_width=True, disabled=(st.session_state.slide_idx == total_slides - 1)):
        st.session_state.slide_idx += 1
        st.rerun()
