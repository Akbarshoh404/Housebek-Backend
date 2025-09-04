from app import db
from datetime import datetime
import uuid

class Chat(db.Model):
    __tablename__ = 'chats'
    
    id = db.Column(db.String, primary_key=True, default=lambda: str(uuid.uuid4()))
    user1_id = db.Column(db.String, db.ForeignKey('users.id'), nullable=False)
    user2_id = db.Column(db.String, db.ForeignKey('users.id'), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    
    messages = db.relationship('Message', backref='chat', lazy=True)