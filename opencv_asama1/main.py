from pathlib import Path
import cv2
import numpy as np
import matplotlib.pyplot as plt
import os

# Script'in bulunduğu dizine git
script_dir = os.path.dirname(os.path.abspath(__file__))
os.chdir(script_dir)

print("*"*70)
print("renk ayrımı ve hsv maskelemesi çalışması")
print("*"*70)
#görüntü indirme 
image_bgr = cv2.imread("images/test.jpg")
if image_bgr is None:
    print("Resim yüklenemedi.")
    exit()
print("Resim yüklendi.")    
print(f"boyut: {image_bgr.shape[1]}x{image_bgr.shape[0]}")

#color setlerine geçis
image_gray = cv2.cvtColor(image_bgr, cv2.COLOR_BGR2GRAY)
print("Gri tonlama.")
image_rpg=cv2.cvtColor(image_bgr,cv2.COLOR_BGR2RGB)
print("BGR'den RGB'ye geçiş.")
image_hsv=cv2.cvtColor(image_bgr,cv2.COLOR_BGR2HSV)
print("BGR'den HSV'ye geçiş.")
#hsv ayarları kırmızı renk için
lower_red1=np.array([0, 100, 100])
upper_red1=np.array([10, 255, 255])
lower_red2=np.array([170, 100, 100])
upper_red2=np.array([180, 255, 255])
mask_red1=cv2.inRange(image_hsv,lower_red1,upper_red1)
mask_red2=cv2.inRange(image_hsv,lower_red2,upper_red2)
mask_red=cv2.bitwise_or(mask_red1,mask_red2)
#hsv maskeleme mavi renk için
lower_blue=np.array([100, 150, 0])
upper_blue=np.array([140, 255, 255])
mask_blue=cv2.inRange(image_hsv,lower_blue,upper_blue)
print("HSV maskeleme ayarları tamam")
#Maskeleri orjinal görüntüye uylumama
result_red=cv2.bitwise_and(image_bgr,image_bgr,mask=mask_red)
result_blue=cv2.bitwise_and(image_bgr,image_bgr,mask=mask_blue)

result_red_rpg=cv2.cvtColor(result_red,cv2.COLOR_BGR2RGB)
result_blue_rpg=cv2.cvtColor(result_blue,cv2.COLOR_BGR2RGB)
image_rgb=image_rpg
print("Maskeler uygulandı.")
#sonuç kayıt
cv2.imwrite("outputs/red_mask.jpg",mask_red1)
cv2.imwrite("outputs/blue_mask.jpg",mask_blue)
cv2.imwrite("outputs/red_result.jpg",result_red)
cv2.imwrite("outputs/blue_result.jpg",result_blue)
cv2.imwrite("outputs/hsv.jpg",image_hsv)
cv2.imwrite("outputs/gray.jpg",image_gray)
cv2.imwrite("outputs/orginal_bgr.jpg",image_bgr)
print("Sonuçlar kaydedildi.")
#görsel gösterim 
fig, axes = plt.subplots(2, 3, figsize=(15, 10))
fig.suptitle("🎨 Renk Dönüşümleri ve HSV Maskeleme", fontsize=16, fontweight='bold')

axes[0, 0].imshow(image_rgb)
axes[0, 0].set_title("1. Orijinal BGR → RGB")
axes[0, 0].axis("off")

axes[0, 1].imshow(image_gray, cmap='gray')
axes[0, 1].set_title("2. Grayscale")
axes[0, 1].axis("off")

axes[0, 2].imshow(image_hsv)
axes[0, 2].set_title("3. HSV")
axes[0, 2].axis("off")

axes[1, 0].imshow(mask_red, cmap='gray')
axes[1, 0].set_title("4. Kırmızı Maske")
axes[1, 0].axis("off")

axes[1, 1].imshow(mask_blue, cmap='gray')
axes[1, 1].set_title("5. Mavi Maske")
axes[1, 1].axis("off")

axes[1, 2].imshow(result_red_rpg)
axes[1, 2].set_title("6. Kırmızı Nesne Ayırımı")
axes[1, 2].axis("off")

plt.tight_layout()
plt.savefig("outputs/00_complete_analysis.png", dpi=100, bbox_inches='tight')
print(" Analiz grafiği kaydedildi")

plt.show()

print("\n" + "=" * 70)
print("✨ İŞLEM TAMAMLANDI!")
print("=" * 70)