# başlatmak için
# ./start.sh

#!/bin/bash

# 1. Docker servisini kontrol et ve gerekiyorsa başlat
if ! systemctl is-active --quiet docker; then
    echo "🐳 Docker servisi başlatılıyor..."
    sudo systemctl start docker
fi

# 2. MongoDB konteynerini (mongodb_proje) kontrol et
if [ "$(sudo docker ps -aq -f name=mongodb_proje)" ]; then
    if [ ! "$(sudo docker ps -q -f name=mongodb_proje)" ]; then
        echo "⚙️  Durdurulmuş MongoDB konteyneri başlatılıyor..."
        sudo docker start mongodb_proje
    else
        echo "✅ MongoDB zaten çalışıyor."
    fi
else
    echo "🚀 Yeni MongoDB konteyneri oluşturuluyor..."
    sudo docker run -d --name mongodb_proje -p 27017:27017 mongo:latest
fi

# 3. Streamlit Uygulamasını (app.py) Başlat
echo "🛡️ CyberShield Paneli başlatılıyor..."
# Sanal ortamdaki streamlit'i doğrudan çağırır
./venv/bin/streamlit run app.py