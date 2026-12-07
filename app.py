import streamlit as st
import fitz

st.set_page_config(
    page_title="Statistical Analysis of Freight Costs | Furkan Talha Çolak",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# Beyaz Zemin, Maksimum Sunum Alanı ve Apple Dynamic Island Kontrol Kapsülü
st.markdown("""
    <style>
        /* Streamlit üst barını ve alt rozeti gizle */
        header[data-testid="stHeader"] { display: none !important; }
        footer { display: none !important; }
        #MainMenu { display: none !important; }
        
        /* Sayfa arka planını temiz beyaz yap ve kenar boşluklarını daralt */
        .stApp {
            background-color: #ffffff !important;
        }
        .block-container {
            padding: 0.6rem 1rem 4.2rem 1rem !important;
            max-width: 100% !important;
        }

        /* Ana içerik bloğunu yatayda kesin olarak ortala */
        div[data-testid="stVerticalBlock"] {
            align-items: center !important;
        }

        /* Slayt görselini ekranın %90 yüksekliğine çıkar */
        [data-testid="stImage"] {
            display: flex !important;
            justify-content: center !important;
            margin: 0 auto !important;
        }
        [data-testid="stImage"] img {
            max-height: 90vh !important;
            width: auto !important;
            max-width: 98vw !important;
            object-fit: contain !important;
            border-radius: 14px !important;
            box-shadow: 0 14px 40px rgba(0, 0, 0, 0.10) !important;
            border: 1px solid #e5e7eb !important;
        }

        /* Apple Dynamic Island Tasarımı (Alt Kontrol Kapsülü) */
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

        /* Üzerine gelindiğinde hafif Dinamik Ada büyüme efekti */
        div[data-testid="stHorizontalBlock"]:hover {
            transform: translateX(-50%) scale(1.02) !important;
        }

        /* Kapsül içindeki Geri / İleri butonları */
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

        /* Slayt seçici (Selectbox) - Ada içine gömülü minimalist görünüm */
        div[data-testid="stHorizontalBlock"] [data-baseweb="select"] > div {
            background-color: transparent !important;
            border: none !important;
            min-height: 32px !important;
            height: 32px !important;
            padding-left: 4px !important;
            padding-right: 4px !important;
            box-shadow: none !important;
        }
        div[data-testid="stHorizontalBlock"] [data-baseweb="select
