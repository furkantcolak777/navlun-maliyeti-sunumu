import streamlit as st
import streamlit.components.v1 as components
import fitz
import base64

st.set_page_config(
    page_title="Statistical Analysis of Freight Costs | Furkan Talha Çolak",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Streamlit arayüzünü tamamen temizle
st.markdown("""
    <style>
        header[data-testid="stHeader"], footer, #MainMenu { display: none !important; }
        .stApp { background-color: #ffffff !important; overflow: hidden !important; }
        .block-container { padding: 0 !important; margin: 0 !important; max-width: 100% !important; }
        iframe { border: none !important; display: block !important; }
    </style>
""", unsafe_allow_html=True)

@st.cache_data
def get_base64_slides(pdf_path):
    doc = fitz.open(pdf_path)
    encoded_slides = []
    for page in doc:
        pix = page.get_pixmap(matrix=fitz.Matrix(2.2, 2.2))
        b64 = base64.b64encode(pix.tobytes("png")).decode("utf-8")
        encoded_slides.append(f"data:image/png;base64,{b64}")
    return encoded_slides

slides_data = get_base64_slides("sunum.pdf")
slides_js_array = str(slides_data)

html_code = f"""
<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="UTF-8">
<style>
    * {{ box-sizing: border-box; margin: 0; padding: 0; user-select: none; }}
    body {{
        background-color: #ffffff;
        height: 100vh;
        width: 100vw;
        display: flex;
        flex-direction: column;
        justify-content: center;
        align-items: center;
        overflow: hidden;
        font-family: -apple-system, BlinkMacSystemFont, "SF Pro Text", "Segoe UI", Roboto, sans-serif;
    }}
    .stage {{
        flex: 1;
        width: 100%;
        display: flex;
        justify-content: center;
        align-items: center;
        padding: 12px 16px 68px 16px;
    }}
    #slide-img {{
        max-height: 90vh;
        max-width: 98vw;
        width: auto;
        height: auto;
        object-fit: contain;
        border-radius: 14px;
        box-shadow: 0 14px 40px rgba(0, 0, 0, 0.10);
        border: 1px solid #e5e7eb;
    }}
    /* Apple Dynamic Island Kontrol Kapsülü */
    .dynamic-island {{
        position: fixed;
        bottom: 14px;
        left: 50%;
        transform: translateX(-50%);
        display: flex;
        align-items: center;
        gap: 6px;
        background: rgba(0, 0, 0, 0.92);
        backdrop-filter: blur(20px) saturate(180%);
        -webkit-backdrop-filter: blur(20px) saturate(180%);
        padding: 6px 10px;
        border-radius: 999px;
        border: 1px solid rgba(255, 255, 255, 0.16);
        box-shadow: 0 12px 32px rgba(0, 0, 0, 0.35), inset 0 1px 0 rgba(255, 255, 255, 0.12);
        z-index: 9999;
        transition: transform 0.25s cubic-bezier(0.25, 1, 0.5, 1);
    }}
    .dynamic-island:hover {{
        transform: translateX(-50%) scale(1.02);
    }}
    .nav-btn {{
        border: none;
        background: rgba(255, 255, 255, 0.12);
        color: #ffffff;
        font-size: 13px;
        font-weight: 500;
        height: 32px;
        padding: 0 14px;
        border-radius: 999px;
        cursor: pointer;
        transition: background 0.15s ease, transform 0.1s ease;
    }}
    .nav-btn:hover:not(:disabled) {{
        background: rgba(255, 255, 255, 0.24);
    }}
    .nav-btn:active:not(:disabled) {{
        transform: scale(0.94);
    }}
    .nav-btn:disabled {{
        background: transparent;
        color: rgba(255, 255, 255, 0.25);
        cursor: default;
    }}
    select {{
        background: transparent;
        color: #f5f5f7;
        border: none;
        font-size: 13px;
        font-weight: 600;
        height: 32px;
        padding: 0 8px;
        cursor: pointer;
        outline: none;
        text-align: center;
    }}
    select option {{
        background: #111111;
        color: #ffffff;
    }}
</style>
</head>
<body>

<div class="stage">
    <img id="slide-img" src="" alt="Slide" />
</div>

<div class="dynamic-island">
    <button class="nav-btn" id="prev-btn" onclick="changeSlide(-1)">‹ Geri</button>
    <select id="slide-select" onchange="goToSlide(this.value)"></select>
    <button class="nav-btn" id="next-btn" onclick="changeSlide(1)">İleri ›</button>
</div>

<script>
    const slides = {slides_js_array};
    let currentIdx = 0;

    const imgEl = document.getElementById("slide-img");
    const selectEl = document.getElementById("slide-select");
    const prevBtn = document.getElementById("prev-btn");
    const nextBtn = document.getElementById("next-btn");

    // Açılır menüyü doldur
    slides.forEach((_, idx) => {{
        const opt = document.createElement("option");
        opt.value = idx;
        opt.textContent = `${{idx + 1}} / ${{slides.length}}`;
        selectEl.appendChild(opt);
    }});

    function render() {{
        imgEl.src = slides[currentIdx];
        selectEl.value = currentIdx;
        prevBtn.disabled = currentIdx === 0;
        nextBtn.disabled = currentIdx === slides.length - 1;
    }}

    function changeSlide(step) {{
        const next = currentIdx + step;
        if (next >= 0 && next < slides.length) {{
            currentIdx = next;
            render();
        }}
    }}

    function goToSlide(idx) {{
        currentIdx = parseInt(idx);
        render();
    }}

    // Klavye ok tuşları (Sol / Sağ) desteği
    document.addEventListener("keydown", (e) => {{
        if (e.key === "ArrowRight" || e.key === " ") changeSlide(1);
        if (e.key === "ArrowLeft") changeSlide(-1);
    }});

    render();
</script>
</body>
</html>
"""

components.html(html_code, height=900, scrolling=False)
