from PIL import Image, ImageDraw, ImageFont
import os

def create_app_icon():
    # 256x256 boyutunda ikon oluştur
    size = 256
    img = Image.new('RGBA', (size, size), (0, 0, 0, 0))
    draw = ImageDraw.Draw(img)
    
    # Gradient arka plan
    for i in range(size):
        alpha = int(255 * (1 - i / size))
        color = (30, 30, 46, 255)  # Koyu tema rengi
        draw.rectangle([0, i, size, i+1], fill=color)
    
    # Ana daire (kamera lens)
    center = size // 2
    radius = size // 3
    
    # Dış halka (gümüş)
    draw.ellipse([center-radius-10, center-radius-10, center+radius+10, center+radius+10], 
                fill=(200, 200, 200, 255), outline=(150, 150, 150, 255), width=3)
    
    # İç daire (lens)
    draw.ellipse([center-radius, center-radius, center+radius, center+radius], 
                fill=(50, 50, 70, 255), outline=(100, 100, 120, 255), width=2)
    
    # Lens yansıması
    draw.ellipse([center-radius//2, center-radius//2, center+radius//2, center+radius//2], 
                fill=(70, 70, 90, 200))
    
    # Küçük yansıma
    draw.ellipse([center-radius//3, center-radius//3, center-radius//6, center-radius//6], 
                fill=(150, 150, 170, 150))
    
    # Film şeridi efekti
    strip_width = 20
    strip_height = size // 6
    
    # Sol film şeridi
    draw.rectangle([10, center-strip_height//2, 10+strip_width, center+strip_height//2], 
                  fill=(100, 100, 120, 255))
    
    # Sağ film şeridi  
    draw.rectangle([size-30, center-strip_height//2, size-10, center+strip_height//2], 
                  fill=(100, 100, 120, 255))
    
    # Film delikler
    for i in range(3):
        y = center - strip_height//2 + (i * strip_height//3) + 10
        draw.ellipse([15, y-3, 25, y+3], fill=(30, 30, 46, 255))
        draw.ellipse([size-25, y-3, size-15, y+3], fill=(30, 30, 46, 255))
    
    # Farklı boyutlarda kaydet
    sizes = [16, 32, 48, 64, 128, 256]
    
    for s in sizes:
        resized = img.resize((s, s), Image.Resampling.LANCZOS)
        resized.save(f'icon_{s}.png')
    
    # ICO dosyası oluştur (Windows için)
    img.save('app_icon.ico', format='ICO', sizes=[(16,16), (32,32), (48,48), (64,64), (128,128), (256,256)])
    
    print("✅ İkon dosyaları oluşturuldu:")
    print("   - app_icon.ico (Windows)")
    for s in sizes:
        print(f"   - icon_{s}.png")

if __name__ == "__main__":
    try:
        create_app_icon()
    except ImportError:
        print("❌ PIL (Pillow) kütüphanesi gerekli!")
        print("Yüklemek için: pip install Pillow")
    except Exception as e:
        print(f"❌ Hata: {e}")