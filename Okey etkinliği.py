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
            st.session_state.tur_sayaci = 1
            st.rerun()

    with col2:
        oyuncu_sayisi = len(st.session_state.oyuncular)
        st.subheader(f"Kayıtlı Oyuncular ({oyuncu_sayisi} Kişi)")

        if st.session_state.oyuncular:
            st.write(", ".join(st.session_state.oyuncular))
            st.divider()

            if st.button("🎲 Rastgele 2'şerli Takımları Oluştur ve 4 Gruba Böl"):
                havuz = st.session_state.oyuncular.copy()
                random.shuffle(havuz)

                takimlar = []
                for i in range(0, len(havuz) - 1, 2):
                    no = len(takimlar) + 1
                    p1 = havuz[i]
                    p2 = havuz[i + 1]
                    takim_adi = f"Takım {no} ({p1} & {p2})"
                    takimlar.append(takim_adi)

                if len(havuz) % 2 == 1:
                    kalan_kisi = havuz[-1]
                    st.warning(f"⚠️ Oyuncu sayısı tek olduğu için **{kalan_kisi}** dışarıda kaldı.")

                st.session_state.takimlar = takimlar

                # 4 Gruba Bölme İşlemi
                grup_isimleri = ["Grup A", "Grup B", "Grup C", "Grup D"]
                yeni_gruplar = {g: [] for g in grup_isimleri}
                for index, takim in enumerate(takimlar):
                    secilen_grup = grup_isimleri[index % 4]
                    yeni_gruplar[secilen_grup].append(takim)

                st.session_state.gruplar = yeni_gruplar
                st.success(f"Toplam {len(takimlar)} takım oluşturuldu ve 4 gruba dağıtıldı!")
        else:
            st.info("Henüz oyuncu eklenmedi.")

# ==========================================
# SEKME 2: 4'E BÖLÜNMÜŞ TAKIMLAR VE KURA
# ==========================================
with sekme2:
    st.subheader("4'e Bölünmüş Takım Havuzu")

    if not st.session_state.takimlar:
        st.info("Önce 1. sekmeden oyuncuları ekleyip takımları oluşturun.")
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
        st.subheader("Kura Çekimi")
        st.write("Eşleşmeleri oluşturmak ve 3. sekmeye aktarmak için butona basın.")

        if st.button("🎰 Kura Çek ve Eşleşmeleri Alt Sekmeye Gönder", type="primary"):
            tum_takimlar = st.session_state.takimlar.copy()
            random.shuffle(tum_takimlar)

            eslesmeler = []
            for i in range(0, len(tum_takimlar) - 1, 2):
                eslesmeler.append({
                    "mac_no": (i // 2) + 1,
                    "takim1": tum_takimlar[i],
                    "takim2": tum_takimlar[i + 1],
                    "durum": "Oynanacak"
                })

            if len(tum_takimlar) % 2 == 1:
                eslesmeler.append({
                    "mac_no": len(eslesmeler) + 1,
                    "takim1": tum_takimlar[-1],
                    "takim2": "BAY (Otomatik Tur Atladı)",
                    "durum": "Tur Geçti"
                })

            st.session_state.tur_listesi = eslesmeler
            st.success("✅ Kura çekildi! Eşleşmeler '3️⃣ Aktif Tur Listesi & Eleme' sekmesine eklendi.")

# ==========================================
# SEKME 3: ALT SEKME LİSTESİ, ELEME VE SONRAKİ TUR
# ==========================================
with sekme3:
    aktif_takim_sayisi = len(st.session_state.takimlar)
    tur_basligi = tur_adi_belirle(aktif_takim_sayisi)

    st.subheader(f"📋 {tur_basligi} - Maç ve Eleme Listesi")

    if not st.session_state.tur_listesi:
        st.info("Henüz kura çekilmedi. 2. sekmeden kura çekerek listeyi oluşturun.")
    else:
        st.write("Turu geçen takımı seçip **'Kaybedeni Ele'** butonuna basın.")

        for idx, mac in enumerate(st.session_state.tur_listesi):
            with st.container(border=True):
                c1, c2, c3 = st.columns([3, 2, 2])
                t1 = mac["takim1"]
                t2 = mac["takim2"]
                no = mac["mac_no"]

                with c1:
                    st.markdown(f"**Maç {no}:** `{t1}` **VS** `{t2}`")

                with c2:
                    if t2 == "BAY (Otomatik Tur Atladı)":
                        st.success(f"Turu Geçti: {t1}")
                        kazanan = t1
                    else:
                        kazanan = st.radio(
                            "Kazanan Takım:",
                            [t1, t2],
                            key=f"kazanan_{st.session_state.tur_sayaci}_{idx}",
                            horizontal=True
                        )

                with c3:
                    if t2 != "BAY (Otomatik Tur Atladı)":
                        btn_key = f"ele_{st.session_state.tur_sayaci}_{idx}"
                        if st.button("🗑️ Kaybedeni Ele & Listeden Sil", key=btn_key):
                            if kazanan == t1:
                                kaybeden = t2
                            else:
                                kaybeden = t1

                            if kaybeden in st.session_state.takimlar:
                                st.session_state.takimlar.remove(kaybeden)

                            for g in st.session_state.gruplar:
                                if kaybeden in st.session_state.gruplar[g]:
                                    st.session_state.gruplar[g].remove(kaybeden)

                            st.session_state.tur_listesi.pop(idx)
                            st.rerun()
                    else:
                        bay_key = f"bay_{st.session_state.tur_sayaci}_{idx}"
                        if st.button("✅ Onayla ve Listeden Kaldır", key=bay_key):
                            st.session_state.tur_listesi.pop(idx)
                            st.rerun()

        st.divider()

        # Tur tamamlandığında kalan takımlarla yeni tur başlatma
        if len(st.session_state.tur_listesi) == 0:
            kalan_sayi = len(st.session_state.takimlar)

            if kalan_sayi == 1:
                sampiyon = st.session_state.takimlar[0]
                st.balloons()
                st.success(f"🎉 TURNUVA ŞAMPİYONU: **{sampiyon}** 🎉")
            elif kalan_sayi > 1:
                st.info(f"Bu tur tamamlandı! Kalan takım sayısı: **{kalan_sayi}**")
                if st.button("➡️ Kalan Takımlarla Yeni Tur Kurası Çek", type="primary"):
                    st.session_state.tur_sayaci += 1
                    kalanlar = st.session_state.takimlar.copy()
                    random.shuffle(kalanlar)

                    yeni_eslesmeler = []
                    for i in range(0, len(kalanlar) - 1, 2):
                        yeni_eslesmeler.append({
                            "mac_no": (i // 2) + 1,
                            "takim1": kalanlar[i],
                            "takim2": kalanlar[i + 1],
                            "durum": "Oynanacak"
                        })

                    if len(kalanlar) % 2 == 1:
                        yeni_eslesmeler.append({
                            "mac_no": len(yeni_eslesmeler) + 1,
                            "takim1": kalanlar[-1],
                            "takim2": "BAY (Otomatik Tur Atladı)",
                            "durum": "Tur Geçti"
                        })

                    st.session_state.tur_listesi = yeni_eslesmeler
                    st.rerun()
