from cryptography.fernet import Fernet
import hashlib

# Yeni bir anahtar oluşturmak için: Fernet.generate_key() kullanabilirsin.
# Aşağıdaki örnek bir anahtardır:
key = b'uK7_Yv-N2d5_G1-2B_R9e7U1-jL9aZ9k-X8yV6z5w4s=' 
cipher = Fernet(key)

def encrypt_data(data):
    if not data: return None
    return cipher.encrypt(data.encode()).decode()

def decrypt_data(enc_data):
    if not enc_data: return None
    return cipher.decrypt(enc_data.encode()).decode()

def hash_data(data):
    if not data: return None
    return hashlib.sha256(data.encode()).hexdigest()