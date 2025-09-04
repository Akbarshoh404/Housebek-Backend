import os
from dotenv import load_dotenv

load_dotenv()

class Config:
    MONGO_URI = os.getenv('MONGO_URI', 'mongodb+srv://akb:123@cluster0.im5d97y.mongodb.net/rental_db?retryWrites=true&w=majority')
    SECRET_KEY = os.getenv('SECRET_KEY', '3989aa98c20323b3df7540265a1fa66433acc882816b550479a815109d1c7814')