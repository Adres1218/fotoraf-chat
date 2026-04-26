import os
import time
import sys
from generate import AtlasGenerator
import gradio as gr
from PIL import Image

from rich.console import Console
from rich.panel import Panel
from rich.text import Text
from rich.progress import Progress, SpinnerColumn, TextColumn

console = Console()

# ATLAS AI V19.0 - IMMORTAL
def get_banner():
    banner_text = Text("🛡️ ATLAS AI V19.0 - IMMORTAL (ÖLÜMSÜZ) 🛡️", style="bold cyan", justify="center")
    return Panel(banner_text, border_style="blue", padding=(1, 2))

def print_banner():
    console.print(get_banner())
    console.print("[bold green]Yerel sistem aktif. Sunucu hatası yok.[/bold green]\n")

class AtlasStudio:
    def __init__(self):
        self.generator = None

    def load_model(self, use_lora=False):
        # Eğer jeneratör zaten varsa ve LoRA durumu değişmişse yeniden yükle
        if self.generator is not None:
            # Mevcut jeneratörün LoRA durumunu kontrol etmek zor olabilir, bu yüzden basit tutuyoruz
            pass

        lora_path = "models/atlas-lora.safetensors"
        if not use_lora or not os.path.exists(lora_path):
            lora_path = None
            if use_lora: console.print("[bold yellow]⚠️ Özel model bulunamadı, standart modda devam ediliyor.[/bold yellow]")
        else:
            console.print("[bold green]🧬 ÖZEL STİLİNİZ (LoRA) AKTİF EDİLDİ![/bold green]")
            
        with console.status("[bold blue]🧠 Atlas Intelligence analiz ediyor...[/bold blue]"):
            self.generator = AtlasGenerator(lora_path=lora_path)
        return self.generator

    def enhance_prompt(self, prompt, style="realistic"):
        # Seçilen stile göre profesyonel anahtar kelimeler ekler
        if style == "film":
            extra = "cinematic lighting, movie shot, 35mm lens, highly detailed, dramatic atmosphere, depth of field"
        elif style == "sanatsal":
            extra = "digital art, masterpiece, intricate details, vibrant colors, stylized, trending on artstation"
        else: # gerçekçi
            extra = "photorealistic, ultra realistic, 8k uhd, Fujifilm, raw photo, natural lighting, sharp focus, highly detailed feathers"
            
        return f"{prompt}, {extra}"

    def cli_mode(self):
        print_banner()
        console.print("[bold yellow]🛡️ Atlas Ultra V6.0 - Akıllı Asistan Aktif![/bold yellow]")
        
        while True:
            base_prompt = input("\n🎨 Ne hayal ediyorsun? (Çıkış: q) > ")
            if base_prompt.lower() == 'q':
                break
            
            # Boyut Sorusu
            print("\n📐 Fotoğraf Boyutu Seçin:")
            print("1: 📱 Telefon (Dikey)")
            print("2: 💻 Bilgisayar (Yatay)")
            print("3: 🔳 Kare (Standart)")
            print("4: 📺 TV (Geniş)")
            size_choice = input("Seçiminiz [3] > ")
            size_map = {"1": "telefon", "2": "bilgisayar", "3": "kare", "4": "tv"}
            size = size_map.get(size_choice, "kare")

            # Özel Stil Sorusu (LoRA)
            use_lora_q = input("\n🧬 Kendi eğittiğin özel stili kullanmak ister misin? (e/h) [h] > ")
            use_lora = True if use_lora_q.lower() == 'e' else False

            # Stil Sorusu
            style_choice = input("\n🎬 Stil ne olsun? (1: Gerçekçi Fotoğraf, 2: Sinematik Film, 3: Sanatsal Çizim) [1] > ")
            style_map = {"1": "realistic", "2": "film", "3": "sanatsal"}
            style = style_map.get(style_choice, "realistic")
            
            # Detay Sorusu
            extra = input("\n✨ Eklemek istediğin özel bir detay var mı? (Örn: yağmurlu, güneşli, neon) > ")
            if extra: base_prompt += f", {extra}"

            try:
                gen = self.load_model(use_lora=use_lora)
                console.print(f"\n[bold blue]⏳ Atlas {size} boyutunda şaheserinizi çiziyor...[/bold blue]")
                
                # Resmi üret
                img = gen.generate(base_prompt, size=size)
                
                filename = f"atlas_{int(time.time())}.png"
                img.save(filename)
                console.print(f"\n[bold green]✅ Şaheseriniz hazır![/bold green]")
                console.print(f"🖼️ Dosya: [bold cyan]{filename}[/bold cyan]")
                os.system(f"open {filename}")
            except Exception as e:
                console.print(f"[bold red]⚠️ Hata: {e}[/bold red]")

    def web_ui(self):
        console.print("[bold cyan]💎 Atlas Ultra V5.5 - Premium Arayüz Başlatılıyor...[/bold cyan]")
        
        css = """
        body { background-color: #0b0f19; color: #e5e7eb; }
        .gradio-container { background-color: #0b0f19 !important; border: none !important; }
        #title { text-align: center; color: #3b82f6; font-weight: 800; margin-bottom: 20px; }
        .generate-btn { background: linear-gradient(90deg, #1d4ed8, #3b82f6) !important; color: white !important; border: none !important; transition: all 0.3s ease; }
        .generate-btn:hover { transform: scale(1.02); box-shadow: 0 0 20px rgba(59, 130, 246, 0.5); }
        .status-badge { background-color: #1e293b; padding: 10px; border-radius: 8px; border: 1px solid #334155; margin-bottom: 10px; text-align: center; }
        .output-img { border-radius: 12px; border: 2px solid #334155; box-shadow: 0 10px 30px rgba(0,0,0,0.5); }
        """

        with gr.Blocks(css=css, theme=gr.themes.Default(primary_hue="blue", secondary_hue="slate")) as demo:
            gr.Markdown("# 🛡️ ATLAS AI V19.0 - IMMORTAL (ÖLÜMSÜZ) 🛡️", elem_id="title")
            
            with gr.Column(elem_id="main-container"):
                lora_path = "models/atlas-lora.safetensors"
                status_text = "✅ KENDİ MODELİNİZ AKTİF (Premium LoRA)" if os.path.exists(lora_path) else "⚠️ Standart Model Aktif"
                gr.Markdown(f"<div class='status-badge'> {status_text} </div>")
                
                with gr.Row():
                    with gr.Column(scale=1):
                        prompt = gr.Textbox(label="Hayalinizdeki Sahne", placeholder="Bir uzay gemisi, fütüristik şehir...", lines=3)
                        neg_prompt = gr.Textbox(label="İstenmeyen Detaylar", placeholder="bulanık, kötü kalite, düşük çözünürlük...", value="low quality, blurry, distorted, lowres")
                        
                        with gr.Accordion("⚙️ Gelişmiş Ayarlar", open=False):
                            with gr.Row():
                                steps = gr.Slider(minimum=20, maximum=100, value=50, step=1, label="Netlik (Steps)")
                                cfg = gr.Slider(minimum=1, maximum=20, value=8.5, step=0.5, label="Yaratıcılık")
                        
                        btn = gr.Button("🎨 OLUŞTUR (Generate)", variant="primary", elem_classes="generate-btn")
                    
                    with gr.Column(scale=1):
                        output_img = gr.Image(label="Sonuç", elem_classes="output-img")

            def generate_fn(p, n, s, c):
                gen = self.load_model()
                return gen.generate(p, n, s, c)

            btn.click(fn=generate_fn, inputs=[prompt, neg_prompt, steps, cfg], outputs=output_img)

        demo.launch(share=False, server_port=7860)

if __name__ == "__main__":
    studio = AtlasStudio()
    if len(sys.argv) > 1 and sys.argv[1] == "--web":
        studio.web_ui()
    else:
        studio.cli_mode()
