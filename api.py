from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
import uuid
from generate import AtlasGenerator
import uvicorn

# ATLAS AI V19.0 - API SERVER
app = FastAPI(title="Atlas AI API", description="Flutter entegrasyonu için yerel görsel oluşturma API'sı")

# CORS ayarları (Flutter entegrasyonu için kritik)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Modeli ve LoRA'yı yükle
lora_path = "models/atlas-lora.safetensors"
if not os.path.exists(lora_path):
    lora_path = None

generator = AtlasGenerator(lora_path=lora_path)

# Çıktı klasörü ve statik dosya sunumu
OUTPUT_DIR = "api_outputs"
os.makedirs(OUTPUT_DIR, exist_ok=True)
app.mount("/outputs", StaticFiles(directory=OUTPUT_DIR), name="outputs")

class GenerateRequest(BaseModel):
    prompt: str
    negative_prompt: str = ""
    steps: int = 30
    guidance_scale: float = 7.5

@app.post("/generate")
async def generate_image(request: GenerateRequest):
    try:
        # Görseli oluştur
        image = generator.generate(
            prompt=request.prompt,
            negative_prompt=request.negative_prompt,
            steps=request.steps,
            guidance_scale=request.guidance_scale
        )
        
        # Benzersiz bir isimle kaydet
        file_id = f"{uuid.uuid4()}.png"
        file_path = os.path.join(OUTPUT_DIR, file_id)
        image.save(file_path)
        
        # Görselin URL'sini döndür
        # Not: Gerçek cihazlarda localhost yerine IP adresi kullanılmalı
        image_url = f"/outputs/{file_id}"
        
        return {
            "status": "success",
            "image_url": image_url,
            "full_url": f"http://localhost:8000{image_url}"
        }
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
async def root():
    return {
        "message": "🛡️ Atlas AI API Aktif ve Hazır!",
        "endpoints": {
            "generate": "/generate (POST)",
            "health": "/health (GET)",
            "docs": "/docs (Yapay Zeka Dokümantasyonu)"
        }
    }

@app.get("/health")
async def health():
    return {"status": "ready", "model": "Stable Diffusion v1.5"}

if __name__ == "__main__":
    import socket
    def get_ip():
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        try:
            # Herhangi bir adrese bağlanmaya çalışarak gerçek yerel IP'yi bulur
            s.connect(('8.8.8.8', 1))
            IP = s.getsockname()[0]
        except Exception:
            IP = '127.0.0.1'
        finally:
            s.close()
        return IP

    local_ip = get_ip()
    print(f"\n🛡️  ATLAS AI SİSTEMİ BAŞLATILDI  🛡️")
    print(f"🔗 Flutter/Web Bağlantı Adresiniz: http://{local_ip}:8000")
    print(f"📝 API Dokümantasyonu: http://{local_ip}:8000/docs")
    print(f"🚀 İsteklerinizi bu adres üzerinden gönderebilirsiniz.\n")
    
    uvicorn.run(app, host="0.0.0.0", port=8000)
