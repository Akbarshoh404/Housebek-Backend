from flask import Blueprint, request, jsonify
from app import mongo
import uuid
from datetime import datetime

messages_bp = Blueprint('messages', __name__)

@messages_bp.route('/', methods=['GET'])
def get_messages():
    messages = mongo.db.messages.find()
    return jsonify([{
        'id': str(m['_id']),
        'chat_id': m['chat_id'],
        'sender_id': m['sender_id'],
        'receiver_id': m['receiver_id'],
        'message': m['message'],
        'attachments': m.get('attachments', []),
        'read_at': m.get('read_at'),
        'sent_at': m['sent_at']
    } for m in messages])

@messages_bp.route('/<id>', methods=['GET'])
def get_message(id):
    message = mongo.db.messages.find_one_or_404({'_id': id})
    return jsonify({
        'id': str(message['_id']),
        'chat_id': message['chat_id'],
        'sender_id': message['sender_id'],
        'receiver_id': message['receiver_id'],
        'message': message['message'],
        'attachments': message.get('attachments', []),
        'read_at': message.get('read_at'),
        'sent_at': message['sent_at']
    })

@messages_bp.route('/', methods=['POST'])
def create_message():
    data = request.get_json()
    message = {
        '_id': str(uuid.uuid4()),
        'chat_id': data['chat_id'],
        'sender_id': data['sender_id'],
        'receiver_id': data['receiver_id'],
        'message': data['message'],
        'attachments': data.get('attachments', []),
        'read_at': datetime.utcnow() if data.get('read') else None,
        'sent_at': datetime.utcnow()
    }
    mongo.db.messages.insert_one(message)
    return jsonify({'id': message['_id']}), 201

@messages_bp.route('/<id>', methods=['PUT'])
def update_message(id):
    data = request.get_json()
    update_data = {
        'message': data.get('message'),
        'attachments': data.get('attachments'),
        'read_at': datetime.utcnow() if data.get('read') else None,
        'updated_at': datetime.utcnow()
    }
    update_data = {k: v for k, v in update_data.items() if v is not None}
    mongo.db.messages.update_one({'_id': id}, {'$set': update_data})
    return jsonify({'message': 'Message updated'})

@messages_bp.route('/<id>', methods=['DELETE'])
def delete_message(id):
    result = mongo.db.messages.delete_one({'_id': id})
    if result.deleted_count == 0:
        return jsonify({'error': 'Message not found'}), 404
    return jsonify({'message': 'Message deleted'})