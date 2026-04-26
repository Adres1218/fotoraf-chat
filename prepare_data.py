import os
import requests

def download_images():
    print("🖼️ Atlas AI için eğitim resimleri indiriliyor...")
    os.makedirs("dataset/raw", exist_ok=True)
    
    # Kaliteli eğitim resimleri için linkler (Unsplash)
    image_urls = [
        "https://images.unsplash.com/photo-1558981403-c5f91cbba527?q=80&w=1000",
        "https://images.unsplash.com/photo-1558981285-6f0c94958bb6?q=80&w=1000",
        "https://images.unsplash.com/photo-1558981359-219d6364c9c8?q=80&w=1000",
        "https://images.unsplash.com/photo-1558981033-0f0309284409?q=80&w=1000"
    ]
    
    for i, url in enumerate(image_urls):
        try:
            print(f"📥 Resim {i+1} indiriliyor...")
            response = requests.get(url, timeout=10)
            if response.status_code == 200:
                with open(f"dataset/raw/atlas_{i+1}.jpg", "wb") as f:
                    f.write(response.content)
            else:
                print(f"⚠️ Hata: {url} indirilemedi (Durum kodu: {response.status_code})")
        except Exception as e:
            print(f"❌ Hata oluştu: {e}")

    print("✅ Veri hazırlama tamamlandı! 'dataset/raw' klasörüne bakabilirsin.")

if __name__ == "__main__":
    download_images()
