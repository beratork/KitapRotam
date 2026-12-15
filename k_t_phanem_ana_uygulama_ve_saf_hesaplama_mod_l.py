"""
Kütüphanem - Akıllı Kitap Takip ve Okuma Hedefi Uygulaması
Ders: MYE104 Yapay Zekâ Destekli Modern Yazılım Geliştirme
Özellik: Günlük Okuma Hızı ve Hedef Tamamlama Tahmini (Saf Fonksiyon)
"""

from datetime import date, timedelta
import math
import unittest


def okuma_hedefi_hesapla(toplam_sayfa: int, okunan_sayfa: int, gunluk_sayfa_hizi: int, baslangic_tarihi: date = None) -> dict:
    """
    Kullanıcının kalan sayfa sayısını, tahmini bitiş süresini (gün),
    bitiş tarihini ve okuma durumunu hesaplayan saf (pure) fonksiyon.

    Parametreler:
        toplam_sayfa (int): Kitabın toplam sayfa sayısı (> 0 olmalıdır).
        okunan_sayfa (int): Şu ana kadar okunan sayfa sayısı (>= 0 olmalıdır).
        gunluk_sayfa_hizi (int): Günlük ortalama okunan sayfa sayısı (> 0 olmalıdır).
        baslangic_tarihi (date, opsiyonel): Hesaplamanın yapılacağı baz tarih.

    Dönüş Değeri:
        dict: kalan_sayfa, tahmini_gun, bitis_tarihi, ilerleme_yuzdesi ve durum bilgilerini içerir.
    """
    if baslangic_tarihi is None:
        baslangic_tarihi = date.today()

    # Girdi doğrulama kontrolleri
    if toplam_sayfa <= 0:
        raise ValueError("Toplam sayfa sayısı 0'dan büyük olmalıdır.")
    if okunan_sayfa < 0:
        raise ValueError("Okunan sayfa sayısı negatif olamaz.")
    if okunan_sayfa > toplam_sayfa:
        raise ValueError("Okunan sayfa sayısı toplam sayfa sayısından fazla olamaz.")
    if gunluk_sayfa_hizi <= 0:
        raise ValueError("Günlük okuma hızı en az 1 sayfa olmalıdır.")

    kalan_sayfa = toplam_sayfa - okunan_sayfa
    ilerleme_yuzdesi = round((okunan_sayfa / toplam_sayfa) * 100, 1)

    # Sınır değer durumu: Kitap tamamen okunmuşsa
    if kalan_sayfa == 0:
        return {
            "kalan_sayfa": 0,
            "tahmini_gun": 0,
            "bitis_tarihi": baslangic_tarihi.isoformat(),
            "ilerleme_yuzdesi": 100.0,
            "durum": "Tamamlandı"
        }

    # Kalan gün sayısını yukarı yuvarlayarak hesapla (ör. 1.2 gün -> 2 gün)
    tahmini_gun = math.ceil(kalan_sayfa / gunluk_sayfa_hizi)
    bitis_tarihi = baslangic_tarihi + timedelta(days=tahmini_gun)

    if ilerleme_yuzdesi >= 75.0:
        durum = "Bitmeye Çok Yakın"
    elif ilerleme_yuzdesi >= 25.0:
        durum = "İyi İlerliyor"
    else:
        durum = "Yeni Başlandı"

    return {
        "kalan_sayfa": kalan_sayfa,
        "tahmini_gun": tahmini_gun,
        "bitis_tarihi": bitis_tarihi.isoformat(),
        "ilerleme_yuzdesi": ilerleme_yuzdesi,
        "durum": durum
    }


class TestOkumaHedefiHesapla(unittest.TestCase):
    """Kabul ölçütlerini ve sınır değerlerini doğrulayan birim testleri."""

    def setUp(self):
        self.sabit_tarih = date(2026, 5, 10)

    def test_kabul_olcutu_1_standart_okuma_hesabi(self):
        """Kabul Ölçütü 1: 300 sayfalık kitabın 120 sayfası okunduğunda ve hız 30 ise 6 gün kalmalıdır."""
        sonuc = okuma_hedefi_hesapla(300, 120, 30, self.sabit_tarih)
        self.assertEqual(sonuc["kalan_sayfa"], 180)
        self.assertEqual(sonuc["tahmini_gun"], 6)
        self.assertEqual(sonuc["bitis_tarihi"], "2026-05-16")
        self.assertEqual(sonuc["ilerleme_yuzdesi"], 40.0)
        self.assertEqual(sonuc["durum"], "İyi İlerliyor")

    def test_kabul_olcutu_2_kusuratli_gun_yukari_yuvarlama(self):
        """Kabul Ölçütü 2: Kalan sayfa hıza tam bölünmüyorsa tahmini gün yukarı yuvarlanmalıdır."""
        sonuc = okuma_hedefi_hesapla(250, 200, 20, self.sabit_tarih)
        # Kalan 50 sayfa / 20 hız = 2.5 -> 3 gün olmalı
        self.assertEqual(sonuc["kalan_sayfa"], 50)
        self.assertEqual(sonuc["tahmini_gun"], 3)
        self.assertEqual(sonuc["durum"], "Bitmeye Çok Yakın")

    def test_kabul_olcutu_3_sinir_deger_tamamlanmis_kitap(self):
        """Kabul Ölçütü 3 (Sınır Değer): Okunan sayfa toplam sayfaya eşit olduğunda kalan gün 0 olmalıdır."""
        sonuc = okuma_hedefi_hesapla(400, 400, 25, self.sabit_tarih)
        self.assertEqual(sonuc["kalan_sayfa"], 0)
        self.assertEqual(sonuc["tahmini_gun"], 0)
        self.assertEqual(sonuc["bitis_tarihi"], "2026-05-10")
        self.assertEqual(sonuc["ilerleme_yuzdesi"], 100.0)
        self.assertEqual(sonuc["durum"], "Tamamlandı")

    def test_kabul_olcutu_4_sinir_deger_hatali_girdiler(self):
        """Kabul Ölçütü 4 (Sınır Değer): Günlük hız 0 veya okunan sayfa toplamdan büyükse hata fırlatmalıdır."""
        with self.assertRaises(ValueError):
            okuma_hedefi_hesapla(200, 50, 0, self.sabit_tarih)
        with self.assertRaises(ValueError):
            okuma_hedefi_hesapla(200, 201, 20, self.sabit_tarih)


def konsol_arayuzu():
    """Kullanıcının terminal üzerinden özelliği test etmesini sağlayan basit arayüz."""
    print("=== KÜTÜPHANEM: OKUMA HEDEFİ HESAPLAYICI ===")
    try:
        toplam = int(input("Kitabın toplam sayfa sayısı: "))
        okunan = int(input("Okuduğunuz sayfa sayısı: "))
        hiz = int(input("Günlük ortalama okuma hızınız (sayfa): "))

        sonuc = okuma_hedefi_hesapla(toplam, okunan, hiz)
        print("\n--- HESAPLAMA SONUCU ---")
        print(f"İlerleme Durumu : %{sonuc['ilerleme_yuzdesi']} ({sonuc['durum']})")
        print(f"Kalan Sayfa     : {sonuc['kalan_sayfa']} sayfa")
        print(f"Tahmini Süre    : {sonuc['tahmini_gun']} gün")
        print(f"Tahmini Bitiş   : {sonuc['bitis_tarihi']}")
    except ValueError as hata:
        print(f"\n[HATA]: {hata}")


if __name__ == "__main__":
    # Önce otomatik birim testlerini çalıştır, ardından konsol uygulamasını başlat
    print("Birim testleri çalıştırılıyor...\n")
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(TestOkumaHedefiHesapla)
    runner = unittest.TextTestRunner(verbosity=2)
    test_sonucu = runner.run(suite)

    if test_sonucu.wasSuccessful():
        print("\nTüm testler başarıyla geçti! Uygulama başlatılıyor...\n")
        konsol_arayuzu()