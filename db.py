from pymongo import MongoClient
from datetime import datetime
import hashlib

client = MongoClient("mongodb://localhost:27017/")
db = client["fraud_detection"]

collection = db["transactions"]
users_collection = db["users"]

# Password hashing
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Add user
def add_user(username, password):
    users_collection.insert_one({
        "username": username,
        "password": hash_password(password)
    })

# Verify user
def verify_user(username, password):
    user = users_collection.find_one({"username": username})
    if user and user["password"] == hash_password(password):
        return True
    return False

# Create record (generic)
def create_record(data):
    collection.insert_one(data)

# Save transaction
def save_record(username, amount, transaction_type, location, day, fraud_prob, prediction):
    record = {
        "username": username,
        "amount": amount,
        "transaction_type": transaction_type,
        "location": location,
        "day_of_week": day,
        "fraud_probability": fraud_prob,
        "prediction": prediction,
        "timestamp": datetime.utcnow()
    }
    collection.insert_one(record)

# Get user history
def get_history(username):
    return list(collection.find({"username": username}))