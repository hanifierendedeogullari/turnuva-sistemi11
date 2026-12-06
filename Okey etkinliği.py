import streamlit as st
import random
import base64
import os

st.set_page_config(page_title="Okey Turnuva Sistemi", page_icon="🀄", layout="wide")

def arka_plan_ekle(dosya_adi="logo.png"):
    bg_css = ""
    if os.path.exists(dosya_adi):
        with open(dosya_adi, "rb") as f:
            b64 = base64.b64encode(f.read()).decode()
        bg_css = f"""
        .stApp::before {{
            content: "";
            position: fixed;
            inset: 0;
            background-image: url("data:image/png;base64,{b64}");
            background-repeat: no-repeat;
            background-position: center center;
            background-size: 420px auto;
            opacity: 0.12;
            pointer-events: none;
            z-index: 0;
        }}
        """
    st.markdown(f"""
    <style>
        .stApp {{ background-color: #f8fafc !important; color: #0f172a !important; }}
        header[data-testid="stHeader"] {{ background: transparent !important; }}
        .main .block-container {{ position: relative; z-index: 1; }}
        h1, h2, h3, h4, p, span, label, div {{ color: #0f172a; }}
        div[data-testid="stVerticalBlockBorderWrapper"] {{
            background-color: rgba(255, 255, 255, 0.82) !important;
            border-color: #cbd5e1 !important;
        }}
        {bg_css}
    </style>
    """, unsafe_allow_html=True)

arka_plan_ekle("logo.png")

for k, v in [("takimlar", []), ("tur_listesi", []), ("tur_sayaci", 1), ("gecmis_maclar", []), ("son_puanlar", {})]:
    if k not in st.session_state:
        st.session_state[k] = v

def tur_adi_belirle(n):
    if n == 2: return "🏆 FİNAL"
    if n <= 4: return "🔥 YARI FİNAL"
    if n <= 8: return "⚡ ÇEYREK FİNAL"
    if n <= 16: return "🎯 SON 16 TURU (Çeyrek Final Öncesi)"
    return f"🎯 {st.session_state.tur_sayaci}. ELEME TURU (Çeyrek Final Öncesi)"

st.title("🀄 AKÜ Bilişim Topluluğu — Okey Turnuvası")
st.divider()

# 1. BÖLÜM: TAKIM KAYDI & KURA
st.header("1️⃣ Takım Kaydı & Kura Çekimi")
col1, col2 = st.columns(2)

with col1:
    with st.form("takim_ekle_formu", clear_on_submit=True):
        takim_adi = st.text_input("Takım Adı:", placeholder="Örn: A Takımı")
        oyuncular = st.text_input("Takımdaki Oyuncular:", placeholder="Örn: Ahmet & Mehmet")
        eklendi = st.form_submit_button("➕ Takımı Turnuvaya Ekle", type="primary")

    if eklendi:
        ad = takim_adi.strip() if takim_adi.strip() else f"Takım {len(st.session_state.takimlar) + 1}"
        tam = f"{ad} ({oyuncular.strip()})" if oyuncular.strip() else ad
        st.session_state.takimlar.append(tam)
        st.rerun()

    if st.button("🗑️ Turnuvayı Sıfırla (Yeni Turnuva)"):
        st.session_state.update({"takimlar": [], "tur_listesi": [], "gecmis_maclar": [], "son_puanlar": {}, "tur_sayaci": 1})
        st.rerun()

with col2:
    st.subheader(f"Aktif Takımlar ({len(st.session_state.takimlar)} Takım)")
    for idx, t in enumerate(st.session_state.takimlar):
        c_ad, c_sil = st.columns([4, 1])
        c_ad.write(f"**{idx + 1}.** {t}")
        if c_sil.button("Sil", key=f"sil_{idx}"):
            st.session_state.takimlar.pop(idx)
            st.rerun()

    if st.session_state.takimlar and st.button("🎲 1. Tur Kurasını Çek ve Başlat", type="primary"):
        if len(st.session_state.takimlar) < 2:
            st.warning("En az 2 takım eklemelisiniz.")
        else:
            st.session_state.tur_sayaci = 1
            st.session_state.son_puanlar = {}
            havuz = st.session_state.takimlar.copy()
            random.shuffle(havuz)
            eslesmeler = [{"mac_no": (i // 2) + 1, "t1": havuz[i], "t2": havuz[i + 1], "sebep": ""} for i in range(0, len(havuz) - 1, 2)]
            if len(havuz) % 2 == 1:
                eslesmeler.append({"mac_no": len(eslesmeler) + 1, "t1": havuz[-1], "t2": "BAY", "sebep": "1. Tur Kura Sonucu"})
            st.session_state.tur_listesi = eslesmeler
            st.rerun()

st.divider()
# 2. BÖLÜM: ÇEYREK FİNAL / YARI FİNAL / FİNAL
tur_basligi = tur_adi_belirle(len(st.session_state.takimlar))
st.header(f"2️⃣ {tur_basligi} — Maçlar ve Puan Girişi")
st.caption("Kural: Puanı DÜŞÜK olan üst tura çıkar. 2. turdan itibaren tek takım kalırsa önceki turun en düşük puanlısı BAY geçer.")

if not st.session_state.tur_listesi:
    if len(st.session_state.takimlar) == 1 and st.session_state.gecmis_maclar:
        st.balloons()
        st.success(f"🎉 TURNUVA ŞAMPİYONU: **{st.session_state.takimlar[0]}** 🎉")
    else:
        st.info("Yukarıdan takımları ekleyip '1. Tur Kurasını Çek' butonuna basın.")
else:
    for idx, mac in enumerate(st.session_state.tur_listesi):
        with st.container(border=True):
            t1, t2, sebep = mac["t1"], mac["t2"], mac["sebep"]
            st.markdown(f"#### Maç {mac['mac_no']}: `{t1}` 🆚 `{t2}`")
            if t2 == "BAY":
                st.success(f"Üst tura doğrudan çıktı: **{t1}** ({sebep})")
                if st.button("✅ Onayla ve Kaldır", key=f"bay_{st.session_state.tur_sayaci}_{idx}"):
                    st.session_state.gecmis_maclar.append({"Tur": tur_basligi, "Eşleşme": f"{t1} vs BAY", "Skor": sebep, "Üst Tura Çıkan": t1, "Elenen": "-"})
                    st.session_state.tur_listesi.pop(idx)
                    st.rerun()
            else:
                c1, c2, c3 = st.columns(3)
                p1 = c1.number_input(f"{t1} Puanı:", min_value=0, step=10, key=f"p1_{st.session_state.tur_sayaci}_{idx}")
                p2 = c2.number_input(f"{t2} Puanı:", min_value=0, step=10, key=f"p2_{st.session_state.tur_sayaci}_{idx}")
                c3.write("")
                if c3.button("🏆 Onayla & Üst Tura Çıkar", key=f"onay_{st.session_state.tur_sayaci}_{idx}", type="primary"):
                    if p1 == p2:
                        st.error("Puanlar eşit olamaz!")
                    else:
                        kazanan, kaybeden, k_puan = (t1, t2, p1) if p1 < p2 else (t2, t1, p2)
                        st.session_state.son_puanlar[kazanan] = k_puan
                        st.session_state.takimlar.remove(kaybeden)
                        st.session_state.son_puanlar.pop(kaybeden, None)
                        st.session_state.gecmis_maclar.append({"Tur": tur_basligi, "Eşleşme": f"{t1} vs {t2}", "Skor": f"{p1} - {p2}", "Üst Tura Çıkan": kazanan, "Elenen": kaybeden})
                        st.session_state.tur_listesi.pop(idx)
                        st.rerun()

    if not st.session_state.tur_listesi and len(st.session_state.takimlar) > 1:
        st.info(f"Bu tur bitti! Kalan takım: **{len(st.session_state.takimlar)}**")
        if st.button("➡️ Üst Tur Kurasını Çek", type="primary"):
            st.session_state.tur_sayaci += 1
            kalanlar = st.session_state.takimlar.copy()
            bay_t, bay_p = None, None
            if len(kalanlar) % 2 == 1:
                puanlilar = [t for t in kalanlar if t in st.session_state.son_puanlar]
                if puanlilar:
                    bay_t = min(puanlilar, key=lambda t: st.session_state.son_puanlar[t])
                    bay_p = st.session_state.son_puanlar[bay_t]
                    kalanlar.remove(bay_t)
                else:
                    random.shuffle(kalanlar)
                    bay_t = kalanlar.pop()
            random.shuffle(kalanlar)
            yeni = [{"mac_no": (i // 2) + 1, "t1": kalanlar[i], "t2": kalanlar[i + 1], "sebep": ""} for i in range(0, len(kalanlar) - 1, 2)]
            if bay_t:
                yeni.append({"mac_no": len(yeni) + 1, "t1": bay_t, "t2": "BAY", "sebep": f"En düşük puan ({bay_p})" if bay_p is not None else "Kura"})
            st.session_state.son_puanlar = {}
            st.session_state.tur_listesi = yeni
            st.rerun()

# 3. BÖLÜM: GEÇMİŞ TABLOSU
if st.session_state.gecmis_maclar:
    st.divider()
    st.subheader("📜 Tamamlanan Maçlar ve Turnuva Geçmişi")
    st.table(st.session_state.gecmis_maclar)
