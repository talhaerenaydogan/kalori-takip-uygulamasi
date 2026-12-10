def vki_ve_hedef_hesapla(boy_cm, kilo):
    boy_m = boy_cm / 100
    vki = kilo / (boy_m ** 2)
    ideal_kilo = 22 * (boy_m ** 2)
    alinmasi_gereken = ideal_kilo - kilo
    
    print("\n" + "-" * 45)
    print(f"Vücut Kitle İndeksiniz (VKİ): {vki:.1f}")
    
    if vki < 18.5:
        print("Durum: Zayıf kategorisindesiniz.")
    elif vki < 25:
        print("Durum: Normal kilo aralığındasınız.")
    else:
        print("Durum: İdeal kilonun üzerindesiniz.")
        
    if alinmasi_gereken > 0:
        print(f"İdeal Kilo Hedefi (VKİ 22): {ideal_kilo:.1f} kg (Almanız gereken: +{alinmasi_gereken:.1f} kg)")
        onerilen_kalori = int(kilo * 42)
    else:
        print(f"İdeal kilonuza ulaşmışsınız ({ideal_kilo:.1f} kg).")
        onerilen_kalori = int(kilo * 35)
        
    print(f"Önerilen Günlük Kalori Hedefi: {onerilen_kalori} kcal")
    print("-" * 45)
    return onerilen_kalori

def ozet_goster(ogunler, toplam_kalori, hedef_kalori, boy_cm, mevcut_kilo):
    print("\n" + "=" * 45)
    print("       KİLO ALMA - GÜNLÜK KALORİ ÖZETİ")
    print("=" * 45)
    print(f"Boy / Kilo   : {boy_cm} cm / {mevcut_kilo} kg")
    
    if len(ogunler) == 0:
        print("Henüz hiç öğün eklemediniz.")
    else:
        print("\nTüketilen Öğünler:")
        for i, ogun in enumerate(ogunler, 1):
            print(f"{i}. [{ogun['tur']}] {ogun['ad']} - {ogun['kalori']} kcal")
            
    print("-" * 45)
    print(f"Alınan Toplam : {toplam_kalori} kcal")
    print(f"Günlük Hedef  : {hedef_kalori} kcal")
    
    fark = hedef_kalori - toplam_kalori
    if fark > 0:
        print(f"Durum: Hedefe ulaşmak için bugün en az {fark} kcal daha almalısın!")
    elif fark == 0:
        print("Durum: Tam hedeftesin! Günlük kalori ihtiyacını karşıladın.")
    else:
        print(f"Durum: Harika! Hedefinin üzerine +{abs(fark)} kcal koydun (Kalori fazlası sağlandı).")
    print("=" * 45 + "\n")

def ana_program():
    print("--- Boy & Kilo Endeksli Kalori Takip Uygulaması ---")
    
    while True:
        try:
            boy = float(input("Boyunuz (cm cinsinden, örn: 180): "))
            kilo = float(input("Mevcut kilonuz (kg cinsinden, örn: 61): "))
            if boy > 50 and kilo > 20:
                break
            print("Lütfen gerçekçi boy ve kilo değerleri girin.")
        except ValueError:
            print("Hatalı giriş! Lütfen sayı yazın.")

    onerilen = vki_ve_hedef_hesapla(boy, kilo)

    while True:
        secim_hedef = input(f"\nÖnerilen {onerilen} kcal hedefini kullanmak ister misiniz? (e/h): ").lower()
        if secim_hedef == "e":
            hedef = onerilen
            break
        elif secim_hedef == "h":
            try:
                hedef = int(input("Kendi günlük kalori hedefiniz (kcal): "))
                if hedef > 0:
                    break
                print("Lütfen 0'dan büyük bir değer girin.")
            except ValueError:
                print("Hatalı giriş! Tam sayı yazmalısınız.")
        else:
            print("Lütfen sadece 'e' (evet) veya 'h' (hayır) yazın.")

    ogun_listesi = []
    toplam = 0

    while True:
        print("\n[1] Öğün Ekle  [2] Güncel Durumu Gör  [3] Çıkış")
        secim = input("Seçiminiz (1/2/3): ")

        if secim == "1":
            yemek_adi = input("Yediğiniz yemeğin adı: ").strip()
            if not yemek_adi:
                print("Yemek adı boş bırakılamaz.")
                continue
            
            tur_secim = input("Öğün türü ([1] Ana Öğün / [2] Ara Öğün): ")
            ogun_turu = "Ana Öğün" if tur_secim == "1" else "Ara Öğün"
                
            try:
                kalori = int(input(f"{yemek_adi} kaç kalori?: "))
                if kalori < 0:
                    print("Kalori negatif olamaz.")
                    continue
                ogun_listesi.append({"ad": yemek_adi, "kalori": kalori, "tur": ogun_turu})
                toplam += kalori
                print(f"-> [{ogun_turu}] '{yemek_adi}' ({kalori} kcal) eklendi.")
            except ValueError:
                print("Hatalı giriş! Kalori miktarını sayı olarak girmelisiniz.")

        elif secim == "2":
            ozet_goster(ogun_listesi, toplam, hedef, boy, kilo)

        elif secim == "3":
            ozet_goster(ogun_listesi, toplam, hedef, boy, kilo)
            print("Program sonlandırıldı. Bol kalorili günler!")
            break
        else:
            print("Geçersiz seçim! Lütfen 1, 2 veya 3'e basın.")
if __name__ == "__main__":
    ana_program()
    