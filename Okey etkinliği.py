import streamlit as st
import random

# Sayfa ayarları
st.set_page_config(
    page_title="Okey Turnuva Sistemi",
    page_icon="🀄",
    layout="wide"
)

# Hafıza (Session State) Başlatma
if "takimlar" not in st.session_state:
    st.session_state.takimlar = []
if "tur_listesi" not in st.session_state:
    st.session_state.tur_listesi = []
if "tur_sayaci" not in st.session_state:
    st.session_state.tur_sayaci = 1
if "gecmis_maclar" not in st.session_state:
    st.session_state.gecmis_maclar = []
if "son_puanlar" not in st.session_state:
    st.session_state.son_puanlar = {}

def tur_adi_belirle(takim_sayisi):
    if takim_sayisi == 2:
        return "🏆 FİNAL"
    elif takim_sayisi <= 4:
        return "🔥 YARI FİNAL"
    elif takim_sayisi <= 8:
        return "⚡ ÇEYREK FİNAL"
    elif takim_sayisi <= 16:
        return "🎯 SON 16 TURU (Çeyrek Final Öncesi)"
    else:
        return f"🎯 {st.session_state.tur_sayaci}. ELEME TURU (Çeyrek Final Öncesi)"

st.title("🀄 Okey Turnuvası - Doğrudan Eleme Sistemi")
st.write("Takımları ekleyin, kura çekin ve maç sonu puanlarını girerek şampiyonu belirleyin.")

st.divider()

# ==========================================
# BÖLÜM 1: TAKIM EKLEME VE KURA ÇEKİMİ
# ==========================================
st.header("1️⃣ Takım Kaydı & Kura Çekimi")
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("Yeni Takım Ekle")
    varsayilan_ad = f"Takım {len(st.session_state.takimlar) + 1}"
    takim_adi = st.text_input("Takım Adı:", value=varsayilan_ad)
    oyuncular = st.text_input(
        "Takımdaki Oyuncular:",
        placeholder="Örn: Ahmet & Mehmet"
    )

    if st.button("➕ Takımı Turnuvaya Ekle", type="primary"):
        if takim_adi.strip():
            if oyuncular.strip():
                tam_isim = f"{takim_adi.strip()} ({oyuncular.strip()})"
            else:
                tam_isim = takim_adi.strip()

            st.session_state.takimlar.append(tam_isim)
            st.success(f"✅ {tam_isim} eklendi!")
            st.rerun()
        else:
            st.warning("Lütfen bir takım adı girin.")

    st.write("")
    if st.button("🗑️ Turnuvayı Sıfırla (Yeni Turnuva)"):
        st.session_state.takimlar = []
        st.session_state.tur_listesi = []
        st.session_state.gecmis_maclar = []
        st.session_state.son_puanlar = {}
        st.session_state.tur_sayaci = 1
        st.rerun()

with col2:
    takim_sayisi = len(st.session_state.takimlar)
    st.subheader(f"Turnuvadaki Aktif Takımlar ({takim_sayisi} Takım)")

    if st.session_state.takimlar:
        for idx, t in enumerate(st.session_state.takimlar):
            c_ad, c_sil = st.columns([4, 1])
            with c_ad:
                st.write(f"**{idx + 1}.** {t}")
            with c_sil:
                if st.button("Sil", key=f"takim_sil_{idx}"):
                    st.session_state.takimlar.pop(idx)
                    st.rerun()

        st.divider()
        if st.button("🎲 1. Tur Kurasını Çek ve Eşleşmeleri Başlat", type="primary"):
            if len(st.session_state.takimlar) < 2:
                st.warning("Kura çekmek için en az 2 takım eklemelisiniz.")
            else:
                st.session_state.tur_sayaci = 1
                st.session_state.son_puanlar = {}
                havuz = st.session_state.takimlar.copy()
                random.shuffle(havuz)

                eslesmeler = []
                for i in range(0, len(havuz) - 1, 2):
                    eslesmeler.append({
                        "mac_no": (i // 2) + 1,
                        "takim1": havuz[i],
                        "takim2": havuz[i + 1],
                        "bay_sebebi": ""
                    })

                if len(havuz) % 2 == 1:
                    eslesmeler.append({
                        "mac_no": len(eslesmeler) + 1,
                        "takim1": havuz[-1],
                        "takim2": "BAY (Otomatik Tur Atladı)",
                        "bay_sebebi": "1. Tur Kura Sonucu"
                    })

                st.session_state.tur_listesi = eslesmeler
                st.success("✅ 1. Tur kurası çekildi! Eşleşmeler aşağıda açıldı.")
    else:
        st.info("Henüz takım eklenmedi. Sol taraftan takım ekleyerek başlayın.")

st.divider()

# ==========================================
# BÖLÜM 2: ÇEYREK FİNAL / YARI FİNAL / FİNAL VE PUAN GİRİŞİ
# ==========================================
aktif_takim_sayisi = len(st.session_state.takimlar)
tur_basligi = tur_adi_belirle(aktif_takim_sayisi)

st.header(f"2️⃣ {tur_basligi} — Maçlar ve Puan Girişi")
st.caption("Kural: Puanı DÜŞÜK olan takım üst tura çıkar. 2. turdan itibaren tek takım kalırsa önceki turda en düşük puanlı takım BAY geçer.")

if not st.session_state.tur_listesi:
    if len(st.session_state.takimlar) == 1 and len(st.session_state.gecmis_maclar) > 0:
        sampiyon = st.session_state.takimlar[0]
        st.balloons()
        st.success(f"🎉 TURNUVA ŞAMPİYONU: **{sampiyon}** 🎉")
    else:
        st.info("Henüz kura çekilmedi. Yukarıdan takımları ekleyip '1. Tur Kurasını Çek' butonuna basın.")
else:
    for idx, mac in enumerate(st.session_state.tur_listesi):
        with st.container(border=True):
            t1 = mac["takim1"]
