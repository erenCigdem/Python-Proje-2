import os

dosya_adi = "dersler.txt"

def ders_ekle():
    print("\n--- YENİ DERS EKLE ---")
    ders_adi = input("Ders adı: ").strip()
    kredi = int(input("Ders kredisi (Örn: 3, 4, 5): "))
    vize = float(input("Vize notu (0-100): "))
    final = float(input("Final notu (0-100): "))

    with open(dosya_adi, "a", encoding="utf-8") as dosya:
        dosya.write(f"{ders_adi}|{kredi}|{vize}|{final}\n")

    print(f"\n[+] '{ders_adi}' dersi başarıyla '{dosya_adi}' dosyasına kaydedildi!")

def dersleri_listele():
    print("\n--- KAYITLI TÜM DERSLER ---")
    if not os.path.exists(dosya_adi):
        print("[!] Henüz kayıtlı hiçbir ders bulunmuyor.")
        return

    with open (dosya_adi, "r", encoding="utf-8") as dosya:
        satirlar = dosya.readlines()

    if len(satirlar) == 0:
        print("[!] Dosya boş, kayıtlı ders yok.")
        return

    print(f"{'No':<4} {'Ders Adı':<25} {'Kredi':<7} {'Vize':<7} {'Final':<7} {'Ort.':<7}")
    print("-" * 60)

    no = 1
    for satir in satirlar:
        if satir.strip() == "":
            continue
        parcalar = satir.strip().split("|")
        ders_adi = parcalar[0]
        kredi = parcalar[1]
        vize = float(parcalar[2])
        final = float(parcalar[3])
        ortalama = (vize * 0.4) + (final * 0.6)
        print(f"{no:<4} {ders_adi:<25} {kredi:<7} {vize:<7.1f} {final:<7.1f} {ortalama:<7.1f}")
        no += 1

def ders_ara():
    print("\n--- DERS ARA ---")

    if not os.path.exists(dosya_adi):
        print("[!] Henüz kayıtlı hiçbir ders bulunmuyor.")
        return

    aranan = input("Aramak istediğiniz dersi yazınız: ").strip().lower()
    
    with open(dosya_adi, "r", encoding="utf-8") as dosya:
        satirlar = dosya.readlines()
    
    bulundu = False
    
    for satir in satirlar:
        if satir.strip() == "":
            continue
        parcalar = satir.strip().split("|")
        ders_adi = parcalar[0]
        kredi = parcalar[1]
        vize = float(parcalar[2])
        final = float(parcalar[3])
        ortalama = (vize * 0.4) + (final * 0.6)
        if aranan in ders_adi.lower():
            print(f"\nDers Bulundu: {ders_adi}")
            print(f"Kredi: {kredi}, Vize: {vize}, Final: {final}, Ortalama: {ortalama:.1f}")
            bulundu = True
    
    if not bulundu:
        print("[!] Aradığınız isimde bir ders bulunamadı.")

def ders_guncelle():
    print("\n--- DERS BİLGİSİ / NOT GÜNCELLE ---")
    if not os.path.exists(dosya_adi):
        print("[!] Henüz kayıtlı hiçbir ders bulunmuyor.")
        return

    dersleri_listele()

    with open(dosya_adi, "r", encoding="utf-8") as dosya:
        satirlar = dosya.readlines()

    if len(satirlar) == 0:
        return

    secilen_no = int(input("\nGüncellemek istediğiniz dersin numarasını (No) giriniz: "))

    yeni_icerik = ""      
    guncellendi = False   
    no = 1                

    for satir in satirlar:
        if satir.strip() == "":
            continue
        parcalar = satir.strip().split("|")

        if no == secilen_no:
            print(f"\nSeçilen ders: {parcalar[0]} (Kredi: {parcalar[1]}, Vize: {parcalar[2]}, Final: {parcalar[3]})")
            yeni_ad = input("Yeni ders adı: ").strip()
            yeni_kredi = int(input("Yeni kredi: "))
            yeni_vize = float(input("Yeni vize notu: "))
            yeni_final = float(input("Yeni final notu: "))
            yeni_icerik += f"{yeni_ad}|{yeni_kredi}|{yeni_vize}|{yeni_final}\n"
            guncellendi = True
        else:
            yeni_icerik += satir.strip() + "\n"
        no += 1

    if guncellendi:
        with open(dosya_adi, "w", encoding="utf-8") as dosya:
            dosya.write(yeni_icerik)
        print("\n[+] Ders bilgisi başarıyla güncellendi!")
    else:
        print("\n[!] Geçersiz ders numarası girdiniz!")

def ders_sil():
    print("\n--- DERS SİL ---")

    if not os.path.exists(dosya_adi):
        print("[!] Henüz kayıtlı hiçbir ders bulunmuyor.")
        return

    dersleri_listele()

    with open(dosya_adi, "r", encoding="utf-8") as dosya:
        satirlar = dosya.readlines()
        if len(satirlar) == 0:
            return

    secilen_no = int(input("Silmek istediğiniz dersin numarasını (No) giriniz: "))

    yeni_icerik = ""
    silindi = False
    no = 1

    for satir in satirlar:
        if satir.strip() == "":
            continue
        parcalar = satir.strip().split("|")

        if no == secilen_no:
            print(f"\n[-] '{parcalar[0]}' dersi siliniyor...")
            silindi = True
        else:
            yeni_icerik += satir.strip() + "\n"
        no += 1

    if silindi:
        with open(dosya_adi, "w", encoding="utf-8") as dosya:
            dosya.write(yeni_icerik)
        print("\n[+] Ders başarıyla silindi!")
    else:
        print("\n[!] Geçersiz ders numarası girdiniz!")

def harf_ve_katsayi(ortalama):
    if ortalama >= 90:
        return "AA", 4.00
    elif ortalama >= 80:
        return "BA", 3.50
    elif ortalama >= 70:
        return "BB", 3.00
    elif ortalama >= 65:
        return "CB", 2.50
    elif ortalama >= 60:
        return "CC", 2.00
    elif ortalama >= 55:
        return "DC", 1.50
    elif ortalama >= 50:
        return "DD", 1.00
    elif ortalama >= 41:
        return "FD", 0.50
    else:
        return "FF", 0.00

def gno_hesapla():
    print("\n--- DÖNEM GNO (GPA) VE BAŞARI RAPORU ---")

    if not os.path.exists(dosya_adi):
        print("[!] Henüz kayıtlı hiçbir ders bulunmuyor.")
        return

    with open(dosya_adi, "r", encoding="utf-8") as dosya:
        satirlar = dosya.readlines()
        if len(satirlar) == 0:
            print("[!] Hesaplanacak ders yok.")
            return

    toplam_kredi = 0
    toplam_puan = 0.0
    ders_sayisi = 0

    for satir in satirlar:
        if satir.strip() == "":
            continue
        parcalar = satir.strip().split("|")
        ders_adi = parcalar[0]
        kredi = int(parcalar[1])
        vize = float(parcalar[2])
        final = float(parcalar[3])
        ortalama = (vize * 0.4) + (final * 0.6)
        harf, katsayi = harf_ve_katsayi(ortalama)
        print(f"- {ders_adi:<22} | Ort: {ortalama:5.1f} | Harf: {harf} ({katsayi:.2f})")
        toplam_kredi += kredi
        toplam_puan += kredi * katsayi
        ders_sayisi += 1

    if toplam_kredi > 0:
        gno = toplam_puan / toplam_kredi
        print("-" * 60)
        print(f"Toplam Ders Sayısı: {ders_sayisi}, Toplam Kredi: {toplam_kredi}, Dönem GNO: {gno:.2f} / 4.00")
        if gno >= 3.50:
            print("Durum: Yüksek Onur Öğrencisi!")
        elif gno >= 3.00:
            print("Durum: Onur Öğrencisi!")
        elif gno >= 2.00:
            print("Durum: Başarılı")
        else:
            print("Durum: Akademik Uyarı (GNO 2.00 altında)")

def anamenu():
    while True:
        print("\n")
        print("╔═════════════════════════════════════════╗")
        print("║    ÜNİVERSİTE DERS & GNO TAKİP SİSTEMİ  ║")
        print("║                                         ║")
        print("║  1- Yeni Ders Ekle                      ║")
        print("║  2- Tüm Dersleri Listele                ║")
        print("║  3- Ders Ara                            ║")
        print("║  4- Not Güncelle                        ║")
        print("║  5- Ders Sil                            ║")
        print("║  6- Dönem GNO (GPA) Hesapla             ║")
        print("║  7- Çıkış                               ║")
        print("╚═════════════════════════════════════════╝")

        secim = input("Seçiminiz (1-7): ")

        if secim == "1":
            ders_ekle()
        elif secim == "2":
            dersleri_listele()
        elif secim == "3":
            ders_ara()
        elif secim == "4":
            ders_guncelle()
        elif secim == "5":
            ders_sil()
        elif secim == "6":
            gno_hesapla()
        elif secim == "7":
            print("\nProgramdan çıkılıyor... Başarılar dileriz!")
            break
        else:
            print("\n[!] Hatalı seçim yaptınız! Lütfen 1-7 arasında bir değer giriniz.")

anamenu()