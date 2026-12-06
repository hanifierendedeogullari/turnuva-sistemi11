import streamlit as st
import random

# Sayfa ayarları
st.set_page_config(
    page_title="2v2 Eleme Turnuvası Sistemi",
    page_icon="🏆",
    layout="wide"
)

# Hafıza (Session State) Başlatma
if "oyuncular" not in st.session_state:
    st.session_state.oyuncular = []
if "takimlar" not in st.session_state:
    st.session_state.takimlar = []
if "gruplar" not in st.session_state:
    st.session_state.gruplar = {
        "Grup A": [],
        "Grup B": [],
        "Grup C": [],
        "Grup D": []
    }
if "tur_listesi" not in st.session_state:
    st.session_state.tur_listesi = []
if "tur_sayaci" not in st.session_state:
    st.session_state.tur_sayaci = 1

def tur_adi_belirle(takim_sayisi):
    if takim_sayisi == 2:
        return "🏆 FİNAL"
    elif takim_sayisi <= 4:
        return "🔥 YARI FİNAL"
    elif takim_sayisi <= 8:
        return "⚡ ÇEYREK FİNAL"
    else:
        return f"🎯 {st.session_state.tur_sayaci}. ELEME TURU"

st.title("🏆 2'şerli Takım Eleme & Kura Sistemi")
st.write("Oyuncuları girin, 2'şerli takımları kurun, 4 gruba bölün ve turnuvayı yönetin.")

# --- SEKMELER (TABS) ---
sekme1, sekme2, sekme3 = st.tabs([
    "1️⃣ Oyuncu & Takım Kurulumu",
    "2️⃣ 4'lü Gruplar & Kura Çekimi",
    "3️⃣ Aktif Tur Listesi & Eleme"
])

# ==========================================
# SEKME 1: OYUNCU EKLEME VE 2'ŞERLİ TAKIM YAPMA
# ==========================================
with sekme1:
    col1, col2 = st.columns([1, 1])

    with col1:
        st.subheader("Oyuncu Ekle")
        toplu_isim = st.text_area(
            "İsimleri her satıra bir kişi gelecek şekilde yazın:",
            height=200,
            placeholder="Ahmet\nMehmet\nAyşe\nFatma\nCan\nEce\nBurak\nZeynep"
        )
        if st.button("Listeye Oyuncuları Ekle", type="primary"):
            satirlar = toplu_isim.split("\n")
            yeni_isimler = [isim.strip() for isim in satirlar if isim.strip()]
            st.session_state.oyuncular.extend(yeni_isimler)
            st.success(f"{len(yeni_isimler)} oyuncu eklendi!")

        if st.button("Tüm Verileri Sıfırla (Yeni Turnuva)"):
            st.session_state.oyuncular = []
            st.session_state.takimlar = []
            st.session_state.tur_listesi = []
            st.session_state.gruplar = {
                "Grup A": [],
                "Grup B": [],
                "Grup C": [],
                "Grup D": []
            }
