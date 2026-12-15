# Kütüphanem — Akıllı Kitap Takip ve Okuma Hedefi Uygulaması

**Ders:** MYE104 Yapay Zekâ Destekli Modern Yazılım Geliştirme  
**Proje Türü:** Saf Fonksiyon Mimarisi ve Birim Test Odaklı Masaüstü/Konsol Uygulaması  

---

## 1. Proje Açıklaması ve Eklenen Özellik

**Kütüphanem**, kullanıcıların okudukları kitapların ilerleme durumunu takip etmelerini sağlayan hafif bir uygulamadır. Projeye eklenen **"Günlük Okuma Hızı ve Hedef Tamamlama Tahmini"** özelliği; kitabın toplam sayfa sayısını, okunan sayfa miktarını ve kullanıcının günlük ortalama okuma hızını girdi olarak alır.

### Temel Yetenekler
* **Kalan Süre ve Tarih Tahmini:** Kalan sayfa sayısını günlük okuma hızına bölerek yukarı yuvarlama (`math.ceil`) yöntemiyle gerçekçi bitiş gününü ve takvim tarihini hesaplar.
* **Dinamik İlerleme Durumu:** Okuma yüzdesine göre kitabı *"Yeni Başlandı"*, *"İyi İlerliyor"*, *"Bitmeye Çok Yakın"* veya *"Tamamlandı"* olarak sınıflandırır.
* **Sınır Değer Koruması:** Negatif sayfa girişlerini, toplam sayfayı aşan okuma miktarlarını ve sıfır/negatif günlük okuma hızlarını yakalayarak güvenli hata mesajları üretir.

---

## 2. Kurulum ve Çalıştırma Adımları

Bu proje standart Python 3 kütüphaneleri (`datetime`, `math`, `unittest`) ile geliştirilmiştir; harici paket kurulumu gerektirmez.

1. **Depoyu bilgisayarınıza klonlayın:**
   ```bash
   git clone https://github.com/kullanici-adi/kutuphanem-okuma-hedefi.git
   cd kutuphanem-okuma-hedefi
   ```

2. **Uygulamayı ve birim testlerini çalıştırın:**
   ```bash
   python kutuphanem_proje.py
   ```
   *(Komut çalıştırıldığında önce `unittest` test paketi otomatik olarak koşulur, tüm testler yeşil/başarılı olduğunda etkileşimli hesaplama ekranı açılır.)*

3. **Sadece birim testlerini bağımsız çalıştırmak için:**
   ```bash
   python -m unittest -v kutuphanem_proje.py
   ```

---

## 3. Kabul Ölçütleri Özeti

1. **Standart Hesaplama:** 300 sayfalık kitabın 120 sayfası okunduğunda ve günlük hız 30 sayfa olduğunda; kalan sayfa `180`, tahmini gün `6` ve ilerleme `%40.0` olmalıdır.
2. **Küsuratlı Gün Yuvarlama:** Kalan sayfa sayısı günlük hıza tam bölünmüyorsa (ör. 50 sayfa / 20 hız = 2.5 gün) tahmini gün sayısı yukarı yuvarlanarak `3` gün olarak dönmelidir.
3. **Tamamlanmış Kitap (Sınır Değer):** Okunan sayfa sayısı toplam sayfa sayısına eşit olduğunda (`okunan == toplam`), tahmini gün `0`, ilerleme `%100.0` ve durum `"Tamamlandı"` olmalıdır.
4. **Geçersiz Girdi Kontrolü (Sınır Değer):** Günlük okuma hızı `0` veya negatif girildiğinde ya da okunan sayfa toplam sayfadan büyük olduğunda fonksiyon `ValueError` fırlatmalıdır.

---

## 4. Yapay Zekâ Kullanım Beyanı

* **Kullanılan Araç:** Büyük Dil Modeli (LLM) Kodlama Asistanı
* **Kullanım Amacı:** Kabul ölçütlerinin yapılandırılması, saf fonksiyon algoritmasının (`okuma_hedefi_hesapla`) oluşturulması, sınır değer birim testlerinin (`unittest`) yazılması ve proje dokümantasyonunun hazırlanması.
* **Yapay Zekâdan Gelen Bölümler:** `okuma_hedefi_hesapla` fonksiyonunun iskeleti, girdi doğrulama blokları ve `TestOkumaHedefiHesapla` test sınıfındaki 4 adet test metodu.
* **Doğrulama ve Kontrol Süreci:** Üretilen kodlar sınır değerler (`okunan_sayfa == toplam_sayfa`, `gunluk_sayfa_hizi == 0`) ile test edilmiş, karşılaştırma operatörleri kasıtlı olarak değiştirilerek (ör. `<=` yerine `<`) testlerin hata yakalama yeteneği doğrulanmış ve kod tekrar güvenli hâline getirilmiştir.