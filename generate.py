import torch
from diffusers import StableDiffusionPipeline, EulerDiscreteScheduler
from PIL import Image
import os
import time

class AtlasGenerator:
    def __init__(self, model_id="SG161222/Realistic_Vision_V5.1_noVAE", lora_path=None):
        print(f"🧠 Atlas Ultra V6.0 Yükleniyor: {model_id}")
        self.device = "mps" if torch.backends.mps.is_available() else "cpu"
        
        # Modeli yükle
        self.pipe = StableDiffusionPipeline.from_pretrained(
            model_id, 
            torch_dtype=torch.float32,
            safety_checker=None,
            requires_safety_checker=False
        )
        
        self.pipe.scheduler = EulerDiscreteScheduler.from_config(self.pipe.scheduler.config)
        
        if lora_path:
            self.pipe.load_lora_weights(lora_path)
            
        self.pipe = self.pipe.to(self.device)
        if self.device == "mps":
            self.pipe.enable_attention_slicing()

    def expand_prompt(self, prompt):
        # Basit çeviri ve geliştirme (Örn: inek -> cow)
        translation_map = {
            "inek": "cow", "araba": "car", "at": "horse", "tavuk": "chicken",
            "ev": "house", "uzay": "space", "deniz": "sea", "orman": "forest",
            "aslan": "lion", "kedi": "cat", "köpek": "dog", "insan": "human",
            "tarla": "meadow", "çimen": "grass", "çiftlik": "farmyard", "tüy": "feathers"
        }
        words = prompt.lower().split()
        translated_words = [translation_map.get(w, w) for w in words]
        p = " ".join(translated_words)
        
        # Kalite ekleri
        return f"{p}, ultra realistic, highly detailed, photorealistic, 8k uhd, cinematic lighting, masterpiece"

    def generate(self, prompt, negative_prompt="", steps=50, guidance_scale=8.0, size="kare"):
        # Boyut ayarları
        sizes = {
            "telefon": (512, 912),
            "bilgisayar": (912, 512),
            "kare": (512, 512),
            "tv": (1024, 576)
        }
        width, height = sizes.get(size, (512, 512))
        
        full_prompt = self.expand_prompt(prompt)
        print(f"🎨 İşlenen Prompt: {full_prompt}")
        
        image = self.pipe(
            prompt=full_prompt,
            negative_prompt=negative_prompt or "blurry, low quality, distorted, watermark, signature",
            num_inference_steps=steps,
            guidance_scale=guidance_scale,
            width=width,
            height=height
        ).images[0]
        
        return image

if __name__ == "__main__":
    # Test çalıştırması
    generator = AtlasGenerator()
    img = generator.generate("A majestic horse running through a futuristic neon city")
    img.save("sonuc.png")
    print("🖼️ Görüntü kaydedildi: sonuc.png")
