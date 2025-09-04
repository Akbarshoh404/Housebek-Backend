Flask Rental Backend (MongoDB)
Setup

Install dependencies: pip install -r requirements.txt
Set up MongoDB Atlas or local MongoDB instance
Create .env file with:

MONGO_URI=mongodb+srv://akb:123@cluster0.im5d97y.mongodb.net/rental_db?retryWrites=true&w=majority
SECRET_KEY=your-secret-key


Start server: python app.py

Folder Structure

app.py: Main application
config.py: Configuration settings
routes/: API routes
requirements.txt: Dependencies
models/: Empty package (MongoDB is schemaless)

API Endpoints

Users: /api/users (GET, POST), /api/users/<id> (GET, PUT, DELETE)
Properties: /api/properties (GET, POST), /api/properties/<id> (GET, PUT, DELETE)
Messages: /api/messages (GET, POST), /api/messages/<id> (GET, PUT, DELETE)
Chats: /api/chats (GET, POST), /api/chats/<id> (GET, DELETE)
