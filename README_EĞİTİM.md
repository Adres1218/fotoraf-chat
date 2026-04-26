# 🧬 Kendi Modelini Eğit (Training)

Atlas AI V19.0 ile kendi modelinizi eğitmek için şu adımları izleyin:

## 1. Veri Seti Hazırlama
- `dataset/raw` klasörüne eğitmek istediğiniz en az 10-20 adet yüksek kaliteli fotoğraf koyun.
- Fotoğrafların benzer bir stilde veya aynı nesne/kişi üzerine olması daha iyi sonuç verir.

## 2. Eğitim Süreci (LoRA)
Şu anki sistemde LoRA (Low-Rank Adaptation) kullanarak hızlı eğitim yapabilirsiniz.
Eğitim için gerekli olan `train.py` scripti yakında eklenecek veya `autotrain` kütüphanesini kullanabilirsiniz:

```bash
pip install autotrain-advanced
autotrain dreambooth --model runwayml/stable-diffusion-v1-5 --project-name 'kendi-modelim' --image-path dataset/raw --prompt 'bir fotograf' --resolution 512 --batch-size 1 --lr 1e-4 --fp16
```

## 3. Eğitilen Modeli Kullanma
Eğitim bittiğinde çıkan `.safetensors` dosyasını `ai_studio.py` üzerinden yükleyebilirsiniz.

---
🛡️ **Atlas Intelligence** - *Geleceği siz eğitin.*
