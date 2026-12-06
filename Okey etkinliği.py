# Tur tamamlandığında kalan takımlarla yeni tur başlatma
        if len(st.session_state.tur_listesi) == 0:
            if len(st.session_state.takimlar) == 1:
                st.balloons()
                st.success(f"🎉 TURNUVA ŞAMPİYONU: **{st.session_state.takimlar[0]}** 🎉")
            elif len(st.session_state.takimlar) > 1:
                st.info(f"Bu tur tamamlandı! Kalan takım sayısı: **{len(st.session_state.takimlar)}**")
                if st.button("➡️ Kalan Takımlarla Yeni Tur Kurası Çek", type="primary"):
                    st.session_state.tur_sayaci += 1
                    kalanlar = st.session_state.takimlar.copy()
                    random.shuffle(kalanlar)
                    
                    yeni_eslesmeler = []
                    for i in range(0, len(kalanlar) - 1, 2):
                        yeni_eslesmeler.append({
                            "mac_no": (i // 2) + 1,
                            "takim1": kalanlar[i],
                            "takim2": kalanlar[i+1],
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
