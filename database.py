import os
from pymongo import MongoClient
import logging

# Simple configuration for local mongodb
MONGO_URI = os.getenv("MONGO_URI", "mongodb://localhost:27017")
DB_NAME = "day_insight"

client = None
db = None

def get_db():
    global client, db
    if client is None:
        try:
            client = MongoClient(MONGO_URI, serverSelectionTimeoutMS=5000)
            # Verify connection
            client.admin.command('ping')
            db = client[DB_NAME]
            logging.info(f"Connected to MongoDB at {MONGO_URI}, database: {DB_NAME}")
        except Exception as e:
            logging.error(f"Failed to connect to MongoDB: {e}")
            raise e
    return db

# Initialize connection when module is loaded
try:
    get_db()
except Exception:
    pass
