#  Üniversite Ders & GNO Takip Sistemi (Proje-2)

Vektörel Bilişim Python kursu 2. proje çalışması kapsamında geliştirilen; verileri kalıcı olarak metin dosyasında (`dersler.txt`) saklayan, tam CRUD (Ekle, Listele, Ara, Güncelle, Sil) destekli, 4'lük sistemde dönem **GNO (GPA)** hesaplayabilen ve taşınabilir **`.exe`** olarak çalışabilen konsol uygulamasıdır.

---

##  Proje Klasör Yapısı

    Python-Proje-2/
    ├── gno_takip.py          # Ana Python kaynak kodu
    ├── dersler.txt           # Ders verilerinin saklandığı kalıcı veri dosyası
    ├── dist/
    │   └── gno_takip.exe     # Python gerektirmeden çalışan taşınabilir .exe dosyası
    ├── gorseller/            # Uygulama ekran görüntüleri
    ├── .gitignore            # Geçici build / pycache dosyalarını gizler
    └── README.md             # Proje dokümantasyonu

---

##  Uygulama Özellikleri

| No | Özellik | Açıklama |
| :-: | :--- | :--- |
| **1** | **Yeni Ders Ekle** | Ders adı, kredi, vize ve final notlarını `dersler.txt` dosyasına (`"a"` modu, `utf-8`) kalıcı olarak kaydeder. |
| **2** | **Tüm Dersleri Listele** | Dosyadaki tüm dersleri (`"r"` modu) düzenli sütunlar ve anlık ortalama hesabı ile tablo halinde gösterir. |
| **3** | **Ders Ara** | Büyük/küçük harf duyarlılığı olmadan ders adına göre hızlı arama yapar. |
| **4** | **Not Güncelle** | Sıra numarasına göre seçilen dersin bilgilerini ve notlarını dosya üzerinde (`"w"` modu) kalıcı olarak günceller. |
| **5** | **Ders Sil** | Seçilen numaradaki dersi dosyadan güvenli şekilde siler. |
| **6** | **Dönem GNO (GPA) Hesapla** | 4'lük harf notu sistemine göre (`AA`–`FF`) ağırlıklı GNO, toplam kredi ve başarı durumunu raporlar. |
| **7** | **Taşınabilir `.exe` Desteği** | `PyInstaller` ile tek dosya olarak derlenmiştir; Python kurulu olmayan Windows bilgisayarlarda doğrudan çalışır. |

---

##  Uygulama Ekran Görüntüleri

### 1. Yeni Ders Ekleme
Kullanıcıdan alınan ders adı, kredi, vize ve final bilgileri `dersler.txt` dosyasına kalıcı olarak kaydedilir:

![Yeni Ders Ekle](gorseller/ekle.png)

### 2. Tüm Dersleri Listeleme
Dosyada kayıtlı tüm dersler sıra numarası, kredi, vize, final ve ağırlıklı ortalama sütunlarıyla tablo halinde listelenir:

![Tüm Dersleri Listele](gorseller/listele.png)

### 3. Ders Arama
Girilen kelimeye göre büyük/küçük harf fark etmeksizin kayıtlı dersler içinde arama yapılır:

![Ders Ara](gorseller/ara.png)

### 4. Ders Bilgisi / Not Güncelleme
Seçilen sıra numarasındaki dersin adı, kredisi ve notları dosya üzerinde kalıcı olarak güncellenir:

![Not Güncelle](gorseller/guncelle.png)

### 5. Ders Silme
Seçilen sıra numarasındaki ders `dersler.txt` dosyasından kaldırılır:

![Ders Sil](gorseller/sil.png)

### 6. Dönem GNO (GPA) ve Başarı Raporu
Tüm derslerin 4'lük sistemdeki harf notları, toplam kredi, ağırlıklı dönem GNO'su ve akademik başarı durumu hesaplanır:

![Dönem GNO Hesapla](gorseller/gno.png)

---

##  Nasıl Çalıştırılır?

### 1. Doğrudan `.exe` İle Çalıştırma (Python Gerektirmez)
`dist/gno_takip.exe` dosyasını bilgisayarınıza indirip çift tıklamanız yeterlidir.

### 2. Python Kaynak Kodundan Çalıştırma
Repoyu bilgisayarınıza klonladıktan sonra proje klasöründe şu komutu çalıştırın:

    python gno_takip.py
