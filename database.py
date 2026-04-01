from pymongo import MongoClient
from dotenv import load_dotenv
import os

load_dotenv()

# Get MongoDB connection string from environment variables or use default localhost
mongodb_uri = os.getenv('MONGO_URI', 'mongodb://localhost:27017/')
db_name = os.getenv('DB_NAME', 'rail_madad')

# Create MongoDB client
mongo_client = MongoClient(mongodb_uri)
db = mongo_client[db_name]

# Define collections
users_collection = db['users']
complaints_collection = db['complaints']

# Create indexes
users_collection.create_index("email", unique=True)
complaints_collection.create_index([("user_id", 1), ("timestamp", -1)])
complaints_collection.create_index("category")
complaints_collection.create_index("status") 