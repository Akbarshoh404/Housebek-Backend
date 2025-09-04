from flask import Blueprint, request, jsonify
from app import mongo
import uuid
from datetime import datetime

chats_bp = Blueprint('chats', __name__)

@chats_bp.route('/', methods=['GET'])
def get_chats():
    chats = mongo.db.chats.find()
    return jsonify([{
        'id': str(c['_id']),
        'user1_id': c['user1_id'],
        'user2_id': c['user2_id'],
        'created_at': c.get('created_at')
    } for c in chats])

@chats_bp.route('/<id>', methods=['GET'])
def get_chat(id):
    chat = mongo.db.chats.find_one_or_404({'_id': id})
    messages = mongo.db.messages.find({'chat_id': id})
    return jsonify({
        'id': str(chat['_id']),
        'user1_id': chat['user1_id'],
        'user2_id': chat['user2_id'],
        'created_at': chat.get('created_at'),
        'messages': [{'id': str(m['_id']), 'message': m['message'], 'sent_at': m['sent_at']} for m in messages]
    })

@chats_bp.route('/', methods=['POST'])
def create_chat():
    data = request.get_json()
    chat = {
        '_id': str(uuid.uuid4()),
        'user1_id': data['user1_id'],
        'user2_id': data['user2_id'],
        'created_at': datetime.utcnow()
    }
    mongo.db.chats.insert_one(chat)
    return jsonify({'id': chat['_id']}), 201

@chats_bp.route('/<id>', methods=['DELETE'])
def delete_chat(id):
    result = mongo.db.chats.delete_one({'_id': id})
    if result.deleted_count == 0:
        return jsonify({'error': 'Chat not found'}), 404
    mongo.db.messages.delete_many({'chat_id': id})
    return jsonify({'message': 'Chat deleted'})