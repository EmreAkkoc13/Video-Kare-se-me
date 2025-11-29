# Video Kare Çıkarıcı

Bu program videolardan belirlediğiniz aralıklarla kareler alıp images klasörüne kaydeder.

## Hızlı Kullanım (EXE Dosyası)

**En kolay yol:** `VideoKareCikarici.exe` dosyasını çift tıklayarak çalıştırın!

## Python ile Kullanım

Eğer Python kodunu çalıştırmak istiyorsanız:

1. Gerekli kütüphaneleri yükleyin:
```bash
pip install -r requirements.txt
```

2. Programı çalıştırın:
```bash
python video_frame_extractor.py
```

## Kullanım Adımları

1. Programı çalıştırın (EXE dosyasını çift tıklayın veya Python koduyla)
2. Açılan pencerede:
   - **Video Dosyası:** İşlemek istediğiniz video dosyasını seçin
   - **Çıktı Klasörü:** Karelerin kaydedileceği klasörü belirleyin (varsayılan: images)
   - **Kare Alma Aralığı:** Kaç saniyede bir kare alınacağını seçin (0.5 - 60 saniye arası)
   - **Görüntü Kalitesi:** JPG kalitesini belirleyin (60-100% arası)
   - "Kareleri Çıkar" butonuna tıklayın

## Özellikler

- ✅ Kolay kullanımlı grafik arayüz
- ✅ Ayarlanabilir kare alma aralığı (0.5, 1, 2, 3, 5, 10, 15, 30, 60 saniye)
- ✅ Ayarlanabilir görüntü kalitesi (60-100%)
- ✅ İlerleme çubuğu ile işlem takibi
- ✅ Desteklenen video formatları: MP4, AVI, MOV, MKV, WMV, FLV, WEBM
- ✅ Kareler JPG formatında kaydedilir
- ✅ Tek dosya EXE - kurulum gerektirmez

## Çıktı

Kareler `frame_0_0s.jpg`, `frame_1_0s.jpg`, `frame_2_0s.jpg` şeklinde zaman damgasıyla kaydedilir.

## Dosyalar

- `VideoKareCikarici.exe` - Çalıştırılabilir program dosyası
- `video_frame_extractor.py` - Python kaynak kodu
- `requirements.txt` - Python bağımlılıkları