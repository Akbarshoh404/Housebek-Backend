from pymongo import MongoClient

uri = "mongodb+srv://akb:123@cluster0.im5d97y.mongodb.net/rental_db?retryWrites=true&w=majority"
client = MongoClient(uri)
try:
    client.admin.command('ping')
    print("MongoDB connection successful")
except Exception as e:
    print(f"MongoDB connection failed: {e}")