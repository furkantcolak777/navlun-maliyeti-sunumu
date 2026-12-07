import streamlit as st
import streamlit.components.v1 as components
import fitz
import base64
import os

# -- EVET SUNUM YAPABİLMEK İÇİN WEB SİTESİ TASARLADIM ABİ AYNEN ABİ USB TAŞIMAYIZ ABİ BİZ BU İŞİN AMELESİYİZ ABİ

st.set_page_config(
    page_title="Statistical Analysis of Freight Costs | Furkan Talha Çolak",
    page_icon="🃏",
    layout="wide",
    initial_sidebar_state="collapsed"
)

st.markdown("""
    <style>
        header[data-testid="stHeader"], footer, #MainMenu { display: none !important; }
        .stApp { background-color: #ffffff !important; overflow: hidden !important; }
        .block-container { padding: 0 !important; margin: 0 !important; max-width: 100% !important; }
        iframe {
            position: fixed !important;
            top: 0 !important;
            left: 0 !important;
            width: 100vw !important;
            height: 100dvh !important;
            border: none !important;
            margin: 0 !important;
            padding: 0 !important;
            z-index: 999 !important;
        }
    </style>
""", unsafe_allow_html=True)

@st.cache_data
def get_base64_slides(pdf_path, file_mtime):
    doc = fitz.open(pdf_path)
    encoded_slides = []
    for page in doc:
        pix = page.get_pixmap(matrix=fitz.Matrix(2.2, 2.2))
        b64 = base64.b64encode(pix.tobytes("png")).decode("utf-8")
        encoded_slides.append(f"data:image/png;base64,{b64}")
    return encoded_slides

slides_data = get_base64_slides("sunum.pdf", os.path.getmtime("sunum.pdf"))
slides_js_array = str(slides_data)

html_code = f"""
<!DOCTYPE html>
<html lang="tr">
<head>
<meta charset="UTF-8">
<style>
    * {{ box-sizing: border-box; margin: 0; padding: 0; user-select: none; }}
    html, body {{
        background-color: #ffffff;
        height: 100dvh;
        width: 100vw;
        display: flex;
        flex-direction: column;
        justify-content: space-between;
        align-items: center;
        overflow: hidden;
        outline: none;
        font-family: -apple-system, BlinkMacSystemFont, "SF Pro Text", "Segoe UI", Roboto, sans-serif;
    }}
    .stage {{
        flex: 1;
        width: 100%;
        min-height: 0;
        display: flex;
        justify-content: center;
        align-items: center;
        padding: 1.5vh 2vw 0.5vh 2vw;
    }}
    #slide-img {{
        max-height: 100%;
        max-width: 100%;
        width: auto;
        height: auto;
        object-fit: contain;
        border-radius: clamp(8px, 1.4vh, 16px);
        box-shadow: 0 12px 36px rgba(0, 0, 0, 0.10);
        border: 1px solid #e5e7eb;
    }}
    .dock-wrapper {{
        width: 100%;
        display: flex;
        justify-content: center;
        align-items: center;
        padding: 1vh 0 1.8vh 0;
        flex-shrink: 0;
    }}
    .dynamic-island {{
        display: flex;
        align-items: center;
        gap: clamp(4px, 0.6vw, 8px);
        background: rgba(0, 0, 0, 0.92);
        backdrop-filter: blur(20px) saturate(180%);
        -webkit-backdrop-filter: blur(20px) saturate(180%);
        padding: clamp(4px, 0.7vh, 7px) clamp(8px, 1vw, 12px);
        border-radius: 999px;
        border: 1px solid rgba(255, 255, 255, 0.16);
        box-shadow: 0 10px 28px rgba(0, 0, 0, 0.32), inset 0 1px 0 rgba(255, 255, 255, 0.12);
        transition: transform 0.25s cubic-bezier(0.25, 1, 0.5, 1);
    }}
    .dynamic-island:hover {{
        transform: scale(1.03);
    }}
    .nav-btn {{
        border: none;
        background: rgba(255, 255, 255, 0.12);
        color: #ffffff;
        font-size: clamp(11px, 1.5vh, 14px);
        font-weight: 500;
        height: clamp(26px, 3.8vh, 36px);
        padding: 0 clamp(10px, 1.3vw, 16px);
        border-radius: 999px;
        cursor: pointer;
        transition: background 0.15s ease, transform 0.1s ease;
        white-space: nowrap;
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
        font-size: clamp(11px, 1.5vh, 14px);
        font-weight: 600;
        height: clamp(26px, 3.8vh, 36px);
        padding: 0 clamp(6px, 0.8vw, 10px);
        cursor: pointer;
        outline: none;
        text-align: center;
    }}
    select option {{
        background: #111111;
        color: #ffffff;
    }}
    /* Kumanda "Ekranı Karart" (B / .) tuşu için siyah perde */
    #blackout-screen {{
        display: none;
        position: fixed;
        inset: 0;
        background: #000000;
        z-index: 99999;
        cursor: pointer;
    }}
</style>
</head>
<body tabindex="0" onclick="this.focus()">

<div id="blackout-screen" onclick="toggleBlackout()"></div>

<div class="stage" onclick="changeSlide(1)" title="İleri geçmek için tıklayın veya kumandayı kullanın">
    <img id="slide-img" src="" alt="Slide" />
</div>

<div class="dock-wrapper">
    <div class="dynamic-island">
        <button class="nav-btn" id="prev-btn" onclick="changeSlide(-1)">‹ Geri</button>
        <select id="slide-select" onchange="goToSlide(this.value)"></select>
        <button class="nav-btn" id="next-btn" onclick="changeSlide(1)">İleri ›</button>
    </div>
</div>

<script>
    const slides = {slides_js_array};
    let currentIdx = 0;

    const imgEl = document.getElementById("slide-img");
    const selectEl = document.getElementById("slide-select");
    const prevBtn = document.getElementById("prev-btn");
    const nextBtn = document.getElementById("next-btn");
    const blackoutEl = document.getElementById("blackout-screen");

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
        window.focus();
    }}

    function changeSlide(step) {{
        // Eğer ekran karartılmışsa önce perdeyi kaldır
        if (blackoutEl.style.display === "block") {{
            blackoutEl.style.display = "none";
            return;
        }}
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

    function toggleBlackout() {{
        blackoutEl.style.display = (blackoutEl.style.display === "block") ? "none" : "block";
    }}

    function handleKey(e) {{
        // Tüm slayt kumandalarının kullandığı İLERİ tuşları
        if (["ArrowRight", "ArrowDown", "PageDown", " ", "Enter"].includes(e.key)) {{
            e.preventDefault();
            changeSlide(1);
        }}
        // Tüm slayt kumandalarının kullandığı GERİ tuşları
        else if (["ArrowLeft", "ArrowUp", "PageUp", "Backspace"].includes(e.key)) {{
            e.preventDefault();
            changeSlide(-1);
        }}
        // Kumanda "Ekranı Karart" tuşu (B veya nokta)
        else if (e.key === "b" || e.key === "B" || e.key === ".") {{
            e.preventDefault();
            toggleBlackout();
        }}
    }}

    window.addEventListener("keydown", handleKey);
    // Üst pencereden (Streamlit ana sayfasından) gelen kumanda tuşlarını da yakala
    try {{
        window.parent.document.addEventListener("keydown", handleKey);
    }} catch (err) {{}}

    window.onload = () => {{
        document.body.focus();
        render();
    }};

    render();
</script>
</body>
</html>
"""

components.html(html_code, height=0, scrolling=False)
