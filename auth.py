import hashlib
from db import user_collection

def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

def create_user(username, password):
    user_collection.insert_one({
        "username": username,
        "password": hash_password(password),
        "role": "admin"
    })

def login(username, password):
    user = user_collection.find_one({"username": username})
    if user and user["password"] == hash_password(password):
        return True
    return False