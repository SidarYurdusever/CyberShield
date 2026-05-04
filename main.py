import json
from db import raw_collection, result_collection
from encryption import encrypt_data, decrypt_data, hash_data
from mapreduce import map_function, reduce_function, detect_attacks
from auth import create_user, login

# 1. Login
create_user("admin", "1234") # Veritabanında kullanıcı yoksa bir kez aç
if not login("admin", "1234"):
    print("Giriş başarısız!")
    exit()

print("Giriş başarılı. Airbnb veri seti işleniyor...")

# 2. Dosyayı Oku
with open("İstanbul.json", "r", encoding="utf-8") as f:
    dataset = json.load(f)

# 3. Verileri Şifreleyerek MongoDB'ye Kaydet
raw_collection.delete_many({}) # Eski verileri temizle
print(f"{len(dataset)} kayıt işleniyor...")

for record in dataset:
    processed_record = {
        "ilan_id": record.get("id"),
        "mahalle": record.get("neighbourhood"),
        "oda_tipi": record.get("room_type"),
        "fiyat": record.get("price"),
        "son_inceleme": record.get("last_review"),
        
        # --- İKİ YÖNLÜ ŞİFRELEME (Çözülebilir - Fernet AES) ---
        "host_name_enc": encrypt_data(str(record.get("host_name", "Anonim"))),
        "host_id_enc": encrypt_data(str(record.get("host_id", "0"))),
        "tc_kimlik_enc": encrypt_data(str(record.get("tc_kimlik_no", "Bilinmiyor"))),
        
        # --- TEK YÖNLÜ ŞİFRELEME (Geri Döndürülemez Hash - SHA256) ---
        "license_hash": hash_data(str(record.get("license", "Yok"))),
    }
    raw_collection.insert_one(processed_record)

print("Veriler başarıyla şifrelendi ve kaydedildi.")

# 4. Analiz
all_records = list(raw_collection.find())

# Mahalle Dağılımı (MapReduce)
mapped = map_function(all_records)
reduced = reduce_function(mapped)
print("\nEn Çok İlan Olan Bazı Mahalleler:")
for m in list(reduced.keys())[:5]:
    print(f"- {m}: {reduced[m]} ilan")

print("\nİşlem tamamlandı.")