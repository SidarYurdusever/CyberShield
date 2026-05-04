from pymongo import MongoClient

client = MongoClient("mongodb://localhost:27017/")
db = client["secure_bigdata"]

raw_collection = db["raw_data"]
result_collection = db["analysis_results"]
user_collection = db["users"]