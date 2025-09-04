from flask import Blueprint, request, jsonify
from extensions import mongo, bcrypt   # ✅ import here instead of app
import uuid
from datetime import datetime

users_bp = Blueprint('users', __name__)

@users_bp.route('/', methods=['GET'])
def get_users():
    users = mongo.db.users.find()
    return jsonify([{
        'id': str(u['_id']),
        'full_name': u.get('full_name'),
        'email': u.get('email'),
        'phone': u.get('phone'),
        'role': u.get('role', 'guest'),
        'avatar': u.get('avatar'),
        'bio': u.get('bio'),
        'region': u.get('region'),
        'created_at': u.get('created_at'),
        'updated_at': u.get('updated_at')
    } for u in users])

@users_bp.route('/<id>', methods=['GET'])
def get_user(id):
    user = mongo.db.users.find_one({'_id': id})
    if not user:
        return jsonify({'error': 'User not found'}), 404
    return jsonify({
        'id': str(user['_id']),
        'full_name': user.get('full_name'),
        'email': user.get('email'),
        'phone': user.get('phone'),
        'role': user.get('role', 'guest'),
        'avatar': user.get('avatar'),
        'bio': user.get('bio'),
        'region': user.get('region'),
        'created_at': user.get('created_at'),
        'updated_at': user.get('updated_at')
    })

@users_bp.route('/', methods=['POST'])
def create_user():
    data = request.get_json()
    if not data.get('email') or not data.get('password'):
        return jsonify({'error': 'Email and password are required'}), 400

    user = {
        '_id': str(uuid.uuid4()),
        'full_name': data.get('full_name', data.get('username', '')),
        'email': data['email'],
        'password': bcrypt.generate_password_hash(data['password']).decode('utf-8'),  # Use bcrypt
        'phone': data.get('phone'),
        'role': data.get('role', 'guest'),
        'avatar': data.get('avatar'),
        'bio': data.get('bio'),
        'region': data.get('region'),
        'created_at': datetime.utcnow(),
        'updated_at': datetime.utcnow()
    }

    mongo.db.users.insert_one(user)
    return jsonify({'id': user['_id']}), 201

@users_bp.route('/<id>', methods=['PUT'])
def update_user(id):
    data = request.get_json()
    update_data = {
        'full_name': data.get('full_name', data.get('username')),
        'email': data.get('email'),
        'password': bcrypt.generate_password_hash(data['password']).decode('utf-8') if data.get('password') else None,  # Use bcrypt
        'phone': data.get('phone'),
        'role': data.get('role'),
        'avatar': data.get('avatar'),
        'bio': data.get('bio'),
        'region': data.get('region'),
        'updated_at': datetime.utcnow()
    }
    update_data = {k: v for k, v in update_data.items() if v is not None}
    result = mongo.db.users.update_one({'_id': id}, {'$set': update_data})
    if result.matched_count == 0:
        return jsonify({'error': 'User not found'}), 404
    return jsonify({'message': 'User updated'})

@users_bp.route('/<id>', methods=['DELETE'])
def delete_user(id):
    result = mongo.db.users.delete_one({'_id': id})
    if result.deleted_count == 0:
        return jsonify({'error': 'User not found'}), 404
    return jsonify({'message': 'User deleted'})