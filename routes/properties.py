from flask import Blueprint, request, jsonify
from app import mongo
import uuid
from datetime import datetime

properties_bp = Blueprint('properties', __name__)

@properties_bp.route('/', methods=['GET'])
def get_properties():
    properties = mongo.db.properties.find()
    return jsonify([{
        'id': str(p['_id']),
        'user_id': p['user_id'],
        'title': p['title'],
        'description': p.get('description'),
        'price_per_night': str(p.get('price_per_night')),
        'price_per_week': str(p.get('price_per_week')),
        'price_per_month': str(p.get('price_per_month')),
        'location': p.get('location', {}),
        'max_guests': p.get('max_guests'),
        'num_rooms': p.get('num_rooms'),
        'num_bedrooms': p.get('num_bedrooms'),
        'property_type': p.get('property_type', 'apartment'),
        'status': p.get('status', 'available'),
        'images': p.get('images', []),
        'reviews': p.get('reviews', []),
        'created_at': p.get('created_at'),
        'updated_at': p.get('updated_at')
    } for p in properties])

@properties_bp.route('/<id>', methods=['GET'])
def get_property(id):
    prop = mongo.db.properties.find_one_or_404({'_id': id})
    return jsonify({
        'id': str(prop['_id']),
        'user_id': prop['user_id'],
        'title': prop['title'],
        'description': prop.get('description'),
        'price_per_night': str(prop.get('price_per_night')),
        'price_per_week': str(prop.get('price_per_week')),
        'price_per_month': str(prop.get('price_per_month')),
        'location': prop.get('location', {}),
        'max_guests': prop.get('max_guests'),
        'num_rooms': prop.get('num_rooms'),
        'num_bedrooms': prop.get('num_bedrooms'),
        'property_type': prop.get('property_type', 'apartment'),
        'status': prop.get('status', 'available'),
        'images': prop.get('images', []),
        'reviews': prop.get('reviews', []),
        'created_at': prop.get('created_at'),
        'updated_at': prop.get('updated_at')
    })

@properties_bp.route('/', methods=['POST'])
def create_property():
    data = request.get_json()
    prop = {
        '_id': str(uuid.uuid4()),
        'user_id': data['user_id'],
        'title': data['title'],
        'description': data.get('description'),
        'price_per_night': data.get('price_per_night'),
        'price_per_week': data.get('price_per_week'),
        'price_per_month': data.get('price_per_month'),
        'location': data.get('location', {}),
        'max_guests': data.get('max_guests'),
        'num_rooms': data.get('num_rooms'),
        'num_bedrooms': data.get('num_bedrooms'),
        'property_type': data.get('property_type', 'apartment'),
        'status': data.get('status', 'available'),
        'images': [
            {'id': str(uuid.uuid4()), 'image_url': img, 'created_at': datetime.utcnow()}
            for img in data.get('images', [])
        ],
        'reviews': [],
        'created_at': datetime.utcnow(),
        'updated_at': datetime.utcnow()
    }
    mongo.db.properties.insert_one(prop)
    return jsonify({'id': prop['_id']}), 201

@properties_bp.route('/<id>', methods=['PUT'])
def update_property(id):
    data = request.get_json()
    update_data = {
        'title': data.get('title'),
        'description': data.get('description'),
        'price_per_night': data.get('price_per_night'),
        'price_per_week': data.get('price_per_week'),
        'price_per_month': data.get('price_per_month'),
        'location': data.get('location'),
        'max_guests': data.get('max_guests'),
        'num_rooms': data.get('num_rooms'),
        'num_bedrooms': data.get('num_bedrooms'),
        'property_type': data.get('property_type'),
        'status': data.get('status'),
        'updated_at': datetime.utcnow()
    }
    update_data = {k: v for k, v in update_data.items() if v is not None}
    mongo.db.properties.update_one({'_id': id}, {'$set': update_data})
    return jsonify({'message': 'Property updated'})

@properties_bp.route('/<id>', methods=['DELETE'])
def delete_property(id):
    result = mongo.db.properties.delete_one({'_id': id})
    if result.deleted_count == 0:
        return jsonify({'error': 'Property not found'}), 404
    return jsonify({'message': 'Property deleted'})