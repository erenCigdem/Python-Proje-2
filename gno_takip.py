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

def anamenu():
    while True:
        print("\n")
        print("╔═════════════════════════════════════════╗")
        print("║    ÜNİVERSİTE DERS & GNO TAKİP SİSTEMİ  ║")
        print("║                                         ║")
        print("║  1- Yeni Ders Ekle                      ║")
        print("║  2- Tüm Dersleri Listele                ║")
        print("║  3- Ders Ara                            ║")
        print("║  4- Ders Bilgisi / Not Güncelle         ║")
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
            print("\n>>> Güncelleme özelliği sonraki adımda eklenecek...")
        elif secim == "5":
            print("\n>>> Silme özelliği sonraki adımda eklenecek...")
        elif secim == "6":
            print("\n>>> GNO hesaplama özelliği sonraki adımda eklenecek...")
        elif secim == "7":
            print("\nProgramdan çıkılıyor... Başarılar dileriz!")
            break
        else:
            print("\n[!] Hatalı seçim yaptınız! Lütfen 1-7 arasında bir değer giriniz.")

anamenu()