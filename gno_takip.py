import os

DOSYA_ADI = "dersler.txt"

def ders_ekle():
    print("\n--- YENİ DERS EKLE ---")
    ders_adi = input("Ders adı: ").strip()
    kredi = int(input("Ders kredisi (Örn: 3, 4, 5): "))
    vize = float(input("Vize notu (0-100): "))
    final = float(input("Final notu (0-100): "))

    with open(DOSYA_ADI, "a", encoding="utf-8") as dosya:
        dosya.write(f"{ders_adi} |{kredi}|{vize}|{final}\n")

    print(f"\n[+] '{ders_adi}' dersi başarıyla '{DOSYA_ADI}' dosyasına kaydedildi!")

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
            break
        else:
            print("\n[!] Hatalı seçim yaptınız! Lütfen 1-7 arasında bir değer giriniz.")

anamenu()