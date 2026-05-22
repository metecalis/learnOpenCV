# OpenCV HSV Renk Ayrımı - İndustryel Kalite Kontrol

OpenCV kullanarak HSV renk uzayında belirli renkleri algılayan ve ayıran Python projesi.

## 📋 Proje Açıklaması

Bu proje, endüstriyel ürün kalite kontrol sistemlerinde kullanılabilecek:
- **Bobin/Koni rengi ayırt etme**
- **Kumaş/Pattern kontrolü**
- **Ürün renk sınıflandırması**
- **Defekt algılama**

## 🎯 Özellikler

- ✅ BGR → RGB → HSV renk dönüşümleri
- ✅ Grayscale (Siyah-Beyaz) dönüşümü
- ✅ HSV maskeleme ile renk izolasyonu
- ✅ Kırmızı ve Mavi renk algılaması
- ✅ Matplotlib ile görsel analiz (6 panel)
- ✅ Tüm işlenen görüntülerin kaydı

## 📁 Proje Yapısı

```
opencv_asama1/
├── images/
│   └── test.jpg              # Test görüntüsü
├── outputs/
│   ├── 01_original_bgr.jpg   # Orijinal
│   ├── 02_grayscale.jpg      # Siyah-beyaz
│   ├── 03_hsv.jpg            # HSV renk uzayı
│   ├── 04_mask_red.jpg       # Kırmızı maske
│   ├── 05_mask_blue.jpg      # Mavi maske
│   ├── 06_result_red.jpg     # Ayırılan kırmızı
│   ├── 07_result_blue.jpg    # Ayırılan mavi
│   └── 00_complete_analysis.png  # 6 panel analiz
└── main.py                   # Ana script
```

## 🚀 Kurulum & Çalıştırma

### Gereklilikler
```bash
pip3 install opencv-python numpy matplotlib
```

### Çalıştırma
```bash
cd opencv_asama1
python3 main.py
```

## 🎨 Renk Aralıkları (HSV)

### Kırmızı
- H: 0-10 ve 170-180 (iki aralık!)
- S: 100-255
- V: 100-255

### Mavi
- H: 100-130
- S: 150-255
- V: 0-255

### Turuncu/Sarı (Bobin için)
- H: 10-25
- S: 100-255
- V: 100-255

## 📊 Çıktı Örneği

Script çalıştırılırsa 6 panel görseli içeren matplotlib penceresinde:
1. **Orijinal BGR → RGB** - Renkli orijinal görüntü
2. **Grayscale** - Siyah-beyaz versiyon
3. **HSV** - Renk uzayı gösterimi
4. **Kırmızı Maske** - Binary maske (beyaz=kırmızı)
5. **Mavi Maske** - Binary maske (beyaz=mavi)
6. **Kırmızı Nesne** - İzole edilen kırmızı

## 💡 Kullanım Alanları

- **Endüstri 4.0**: Otomatik ürün kontrolü
- **Kalite Assurance**: Renk standartlığı kontrolü
- **Lojistik**: Paket/bobin sınıflandırması
- **Tekstil**: Kumaş renk kontrolü

## 🔧 Geliştirme Fikirleri

- [ ] İstatistiksel analiz (renk yüzdeleri)
- [ ] Contour algılama
- [ ] Temel şekil (daire, kare) tanıma
- [ ] Canny edge detection
- [ ] Morphological operations
- [ ] Ürün boyut ölçümü

## 📝 Lisans

MIT

---

**Yapan:** Mete  
**Tarih:** Mayıs 2026
