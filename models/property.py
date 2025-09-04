from app import db
from enum import Enum
from datetime import datetime
import uuid

class PropertyType(Enum):
    APARTMENT = 'apartment'
    HOUSE = 'house'
    YURT = 'yurt'

class Status(Enum):
    AVAILABLE = 'available'
    INACTIVE = 'inactive'

class Property(db.Model):
    __tablename__ = 'properties'
    
    id = db.Column(db.String, primary_key=True, default=lambda: str(uuid.uuid4()))
    user_id = db.Column(db.String, db.ForeignKey('users.id'), nullable=False)
    title = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text)
    price_per_night = db.Column(db.DECIMAL(10,2))
    price_per_week = db.Column(db.DECIMAL(10,2))
    price_per_month = db.Column(db.DECIMAL(10,2))
    address = db.Column(db.String(255))
    city = db.Column(db.String(100))
    region = db.Column(db.String(100))
    country = db.Column(db.String(100))
    latitude = db.Column(db.Float)
    longitude = db.Column(db.Float)
    max_guests = db.Column(db.Integer)
    num_rooms = db.Column(db.Integer)
    num_bedrooms = db.Column(db.Integer)
    property_type = db.Column(db.Enum(PropertyType))
    status = db.Column(db.Enum(Status), default=Status.AVAILABLE)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    
    images = db.relationship('PropertyImage', backref='property', lazy=True)
    reviews = db.relationship('Review', backref='property', lazy=True)

class PropertyImage(db.Model):
    __tablename__ = 'property_images'
    
    id = db.Column(db.String, primary_key=True, default=lambda: str(uuid.uuid4()))
    property_id = db.Column(db.String, db.ForeignKey('properties.id'))
    image_url = db.Column(db.Text, nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

class Review(db.Model):
    __tablename__ = 'reviews'
    
    id = db.Column(db.String, primary_key=True, default=lambda: str(uuid.uuid4()))
    property_id = db.Column(db.String, db.ForeignKey('properties.id'))
    user_id = db.Column(db.String, db.ForeignKey('users.id'))
    rating = db.Column(db.Integer, nullable=False)
    comment = db.Column(db.Text)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)