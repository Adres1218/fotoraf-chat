#!/bin/bash
echo "🛡️ Atlas AI Kurulum Sihirbazı Başlatılıyor..."

# Sanal ortam oluştur
if [ ! -d ".venv" ]; then
    echo "📦 Sanal ortam oluşturuluyor (.venv)..."
    python3 -m venv .venv
fi

# Bağımlılıkları yükle
echo "🛠️ Bağımlılıklar yükleniyor..."
./.venv/bin/pip install --upgrade pip
./.venv/bin/pip install -r requirements.txt

echo "✅ Kurulum tamamlandı!"
echo "🚀 Başlatmak için: ./.venv/bin/python ai_studio.py"
echo "🌐 Web arayüzü için: ./.venv/bin/python ai_studio.py --web"
echo "🔌 Flutter API için: ./.venv/bin/python api.py"
