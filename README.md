# 🛡️ CyberShield | Güvenli Büyük Veri İzleyici

Bu proje, büyük veri setlerini şifreleyerek MongoDB üzerinde güvenli bir şekilde saklayan ve analiz eden siber güvenlik odaklı bir sistemdir.

## ✨ Özellikler
* **Hassas Veri Şifreleme:** `encryption.py` ile Fernet (AES) algoritması kullanılarak veriler şifrelenir.
* **Güvenli Hashing:** Lisans bilgileri gibi veriler SHA-256 ile tek yönlü olarak hash'lenir[cite: 5].
* **Büyük Veri Analizi:** Mahalle bazlı ilan yoğunluğu `mapreduce.py` algoritmalarıyla hesaplanır[cite: 8].
* **İnteraktif Panel:** Streamlit tabanlı `app.py` arayüzü ile şifreli ve açık veriler yan yana izlenebilir[cite: 1].

## 🚀 Çalıştırma
1. Docker üzerinden MongoDB'yi başlatın.
2. `pip install -r requirements.txt` ile kütüphaneleri kurun.
3. `streamlit run app.py` komutuyla paneli açın[cite: 1].