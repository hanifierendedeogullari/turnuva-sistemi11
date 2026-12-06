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

def tur_adi_belirle(takim_sayisi):
    if takim_sayisi == 2:
        return "🏆 FİNAL"
    elif takim_sayisi <= 4:
        return "🔥 YARI FİNAL"
    elif takim_sayisi <= 8:
        return "⚡ ÇEYREK FİNAL"
    elif takim_sayisi <= 16:
        return "🎯 SON 16 TURU"
    else:
        return f"🎯 {st.session_state.tur_sayaci}. ELEME TURU"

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
        if st.button("🎲 Turnuva Kurasını Çek ve Eşleşmeleri Başlat", type="primary"):
            if len(st.session_state.takimlar) < 2:
                st.warning("Kura çekmek için en az 2 takım eklemelisiniz.")
            else:
                havuz = st.session_state.takimlar.copy()
                random.shuffle(havuz)

                eslesmeler = []
                for i in range(0, len(havuz) - 1, 2):
                    eslesmeler.append({
                        "mac_no": (i // 2) + 1,
                        "takim1": havuz[i],
                        "takim2": havuz[i + 1]
                    })

                if len(havuz) % 2 == 1:
                    eslesmeler.append({
                        "mac_no": len(eslesmeler) + 1,
                        "takim1": havuz[-1],
                        "takim2": "BAY (Otomatik Tur Atladı)"
                    })

                st.session_state.tur_listesi = eslesmeler
                st.success("✅ Kura çekildi! Eşleşmeler aşağıdaki turnuva tablosuna eklendi.")
    else:
        st.info("Henüz takım eklenmedi. Sol taraftan takım ekleyerek başlayın.")

st.divider()

# ==========================================
# BÖLÜM 2: TURNUVA ELEME TABLOSU VE PUAN GİRİŞİ
# ==========================================
aktif_takim_sayisi = len(st.session_state.takimlar)
tur_basligi = tur_adi_belirle(aktif_takim_sayisi)

st.header(f"2️⃣ {tur_basligi} - Eşleşmeler ve Puan Girişi")
st.caption("Okey Kuralı: Puanı DÜŞÜK olan takım maçı kazanarak bir üst tura yükselir, yüksek puanlı takım elenir.")

if not st.session_state.tur_listesi:
    if len(st.session_state.takimlar) == 1 and len(st.session_state.gecmis_maclar) > 0:
        sampiyon = st.session_state.takimlar[0]
        st.balloons()
        st.success(f"🎉 TURNUVA ŞAMPİYONU: **{sampiyon}** 🎉")
    else:
        st.info("Henüz aktif maç yok. Yukarıdan takımları ekleyip 'Turnuva Kurasını Çek' butonuna basın.")
else:
    for idx, mac in enumerate(st.session_state.tur_listesi):
        with st.container(border=True):
            t1 = mac["takim1"]
            t2 = mac["takim2"]
            no = mac["mac_no"]

            st.markdown(f"#### Maç {no}: `{t1}` 🆚 `{t2}`")

            if t2 == "BAY (Otomatik Tur Atladı)":
                st.success(f"Kurada rakipsiz kaldığı için üst tura çıktı: **{t1}**")
                if st.button("✅ Onayla ve Listeden Kaldır", key=f"bay_{st.session_state.tur_sayaci}_{idx}"):
                    st.session_state.gecmis_maclar.append({
                        "Tur": tur_basligi,
                        "Eşleşme": f"{t1} vs BAY",
                        "Skor": "-",
                        "Üst Tura Çıkan": t1,
                        "Elenen": "-"
                    })
                    st.session_state.tur_listesi.pop(idx)
                    st.rerun()
            else:
                c1, c2, c3 = st.columns([2, 2, 2])

                with c1:
                    puan1 = st.number_input(
                        f"{t1} Puanı:",
                        min_value=0,
                        step=10,
                        value=0,
                        key=f"p1_{st.session_state.tur_sayaci}_{idx}"
                    )

                with c2:
                    puan2 = st.number_input(
                        f"{t2} Puanı:",
                        min_value=0,
                        step=10,
                        value=0,
                        key=f"p2_{st.session_state.tur_sayaci}_{idx}"
                    )

                with c3:
                    st.write("")
                    st.write("")
                    btn_key = f"onay_{st.session_state.tur_sayaci}_{idx}"
                    if st.button("🏆 Puanı Onayla & Üst Tura Çıkar", key=btn_key, type="primary"):
                        if puan1 == puan2:
                            st.error("⚠️ Puanlar eşit! Kazananı belirlemek için farklı puan girin.")
                        else:
                            if puan1 < puan2:
                                kazanan = t1
                                kaybeden = t2
                            else:
                                kazanan = t2
                                kaybeden = t1

                            # Kaybedeni aktif takımlardan çıkar
                            if kaybeden in st.session_state.takimlar:
                                st.session_state.takimlar.remove(kaybeden)

                            # Maçı geçmiş tablosuna kaydet
                            st.session_state.gecmis_maclar.append({
                                "Tur": tur_basligi,
                                "Eşleşme": f"{t1} vs {t2}",
                                "Skor": f"{puan1} - {puan2}",
                                "Üst Tura Çıkan": kazanan,
                                "Elenen": kaybeden
                            })

                            st.session_state.tur_listesi.pop(idx)
                            st.rerun()

    # Tur tamamlandığında kalan takımlarla yeni tur başlatma
    if len(st.session_state.tur_listesi) == 0:
        kalan_sayi = len(st.session_state.takimlar)

        if kalan_sayi == 1:
            sampiyon = st.session_state.takimlar[0]
            st.balloons()
            st.success(f"🎉 TURNUVA ŞAMPİYONU: **{sampiyon}** 🎉")
        elif kalan_sayi > 1:
            st.info(f"Bu tur tamamlandı! Üst tura yükselen takım sayısı: **{kalan_sayi}**")
            if st.button("➡️ Üst Tur Eşleşmeleri İçin Yeni Kura Çek", type="primary"):
                st.session_state.tur_sayaci += 1
                kalanlar = st.session_state.takimlar.copy()
                random.shuffle(kalanlar)

                yeni_eslesmeler = []
                for i in range(0, len(kalanlar) - 1, 2):
                    yeni_eslesmeler.append({
                        "mac_no": (i // 2) + 1,
                        "takim1": kalanlar[i],
                        "takim2": kalanlar[i + 1]
                    })

                if len(kalanlar) % 2 == 1:
                    yeni_eslesmeler.append({
                        "mac_no": len(yeni_eslesmeler) + 1,
                        "takim1": kalanlar[-1],
                        "takim2": "BAY (Otomatik Tur Atladı)"
                    })

                st.session_state.tur_listesi = yeni_eslesmeler
                st.rerun()

# ==========================================
# BÖLÜM 3: OYNANAN MAÇLAR VE ELEME GEÇMİŞİ
# ==========================================
if st.session_state.gecmis_maclar:
    st.divider()
    st.subheader("📜 Tamamlanan Maçlar ve Turnuva Geçmişi")
    st.table(st.session_state.gecmis_maclar)
