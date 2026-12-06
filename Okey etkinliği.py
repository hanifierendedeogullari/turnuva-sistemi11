import streamlit as st
import random

# Sayfa ayarları
st.set_page_config(
    page_title="Okey Turnuvası Eleme Sistemi",
    page_icon="🀄",
    layout="wide"
)

# Hafıza (Session State) Başlatma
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

st.title("🀄 Okey Turnuvası - Takım & Eleme Sistemi")
st.write("Takımları oluşturun, kura çekin ve maç sonu puanlarını girerek düşük puan alanı üst tura çıkarın.")

st.divider()

# ==========================================
# BÖLÜM 1: TAKIM EKLEME VE 4 GRUBA BÖLME
# ==========================================
st.header("1️⃣ Takım Ekleme & Havuz")
col1, col2 = st.columns([1, 1])

with col1:
    st.subheader("Yeni Takım Ekle")
    varsayilan_ad = f"Takım {len(st.session_state.takimlar) + 1}"
    takim_adi = st.text_input("Takım Adı:", value=varsayilan_ad)
    oyuncular = st.text_input(
        "Takımdaki Oyuncular:",
        placeholder="Örn: Ahmet & Mehmet"
    )

    if st.button("➕ Takımı Listeye Ekle", type="primary"):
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
    if st.button("🗑️ Tüm Verileri Sıfırla (Yeni Turnuva)"):
        st.session_state.takimlar = []
        st.session_state.tur_listesi = []
        st.session_state.gruplar = {
            "Grup A": [],
            "Grup B": [],
            "Grup C": [],
            "Grup D": []
        }
        st.session_state.tur_sayaci = 1
        st.rerun()

with col2:
    takim_sayisi = len(st.session_state.takimlar)
    st.subheader(f"Kayıtlı Takımlar ({takim_sayisi} Takım)")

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
        if st.button("🎲 Takımları 4 Gruba Böl ve Kura Çek", type="primary"):
            havuz = st.session_state.takimlar.copy()
            random.shuffle(havuz)

            # 4 Gruba Bölme
            grup_isimleri = ["Grup A", "Grup B", "Grup C", "Grup D"]
            yeni_gruplar = {g: [] for g in grup_isimleri}
            for index, takim in enumerate(havuz):
                secilen_grup = grup_isimleri[index % 4]
                yeni_gruplar[secilen_grup].append(takim)
            st.session_state.gruplar = yeni_gruplar

            # Rastgele Eşleştirme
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
            st.success("✅ Kura çekildi! Gruplar ve eşleşmeler aşağıda oluşturuldu.")
    else:
        st.info("Henüz takım eklenmedi. Sol taraftan takım ekleyebilirsiniz.")

st.divider()

# ==========================================
# BÖLÜM 2: 4'E BÖLÜNMÜŞ TAKIMLAR
# ==========================================
st.header("2️⃣ 4'lü Grup Dağılımı")

if not st.session_state.takimlar:
    st.info("Önce 1. kısımdan takımları ekleyip kura çekin.")
else:
    kolonlar = st.columns(4)
    grup_listesi = list(st.session_state.gruplar.items())

    for idx, (grup_adi, grup_takimlari) in enumerate(grup_listesi):
        with kolonlar[idx]:
            st.markdown(f"### {grup_adi}")
            if grup_takimlari:
                for t in grup_takimlari:
                    st.write(f"- {t}")
            else:
                st.caption("Takım yok")

st.divider()

# ==========================================
# BÖLÜM 3: PUAN GİRİŞİ VE ÜST TURA ÇIKARMA
# ==========================================
aktif_takim_sayisi = len(st.session_state.takimlar)
tur_basligi = tur_adi_belirle(aktif_takim_sayisi)

st.header(f"3️⃣ {tur_basligi} - Puan Girişi ve Eleme")
st.caption("Not: Okey kuralına göre puanı DÜŞÜK olan takım maçı kazanır ve üst tura çıkar.")

if not st.session_state.tur_listesi:
    st.info("Henüz eşleşme yok. 1. kısımdan 'Takımları 4 Gruba Böl ve Kura Çek' butonuna basın.")
else:
    for idx, mac in enumerate(st.session_state.tur_listesi):
        with st.container(border=True):
            t1 = mac["takim1"]
            t2 = mac["takim2"]
            no = mac["mac_no"]

            st.markdown(f"#### Maç {no}: `{t1}` 🆚 `{t2}`")

            if t2 == "BAY (Otomatik Tur Atladı)":
                st.success(f"Turu Otomatik Geçti: **{t1}**")
                if st.button("✅ Onayla ve Listeden Kaldır", key=f"bay_{st.session_state.tur_sayaci}_{idx}"):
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
                            st.error("⚠️ Puanlar eşit! Üst tura çıkacak takımı belirlemek için farklı puan girin.")
                        else:
                            # Düşük puan kazanan, yüksek puan elenen
                            if puan1 < puan2:
                                kazanan = t1
                                kaybeden = t2
                            else:
                                kazanan = t2
                                kaybeden = t1

                            if kaybeden in st.session_state.takimlar:
                                st.session_state.takimlar.remove(kaybeden)

                            for g in st.session_state.gruplar:
                                if kaybeden in st.session_state.gruplar[g]:
                                    st.session_state.gruplar[g].remove(kaybeden)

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
            st.info(f"Bu tur tamamlandı! Üst tura çıkan takım sayısı: **{kalan_sayi}**")
            if st.button("➡️ Üst Tura Çıkanlarla Yeni Kura Çek", type="primary"):
                st.session_state.tur_sayaci += 1
                kalanlar = st.session_state.takimlar.copy
