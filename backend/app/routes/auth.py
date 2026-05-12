"""
Authentication routes
"""

from flask import Blueprint, request, jsonify
from werkzeug.security import generate_password_hash, check_password_hash
from flask_jwt_extended import create_access_token, create_refresh_token
from pymongo import MongoClient
from pymongo.errors import PyMongoError
from datetime import datetime
import logging
import os

auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')
logger = logging.getLogger(__name__)


def get_db():
    """Get MongoDB connection"""
    mongodb_uri = os.getenv('MONGODB_URI', 'mongodb://localhost:27017/edumind_ai')
    db_name = os.getenv('DB_NAME', 'edumind_ai')

    client = MongoClient(mongodb_uri, serverSelectionTimeoutMS=5000)
    client.admin.command('ping')
    return client[db_name]


@auth_bp.route('/signup', methods=['POST'])
def signup():
    """Register new user"""
    try:
        data = request.get_json()
        
        if not data or not data.get('email') or not data.get('password'):
            return jsonify({'error': 'Missing required fields'}), 400
        
        db = get_db()
        users_collection = db['users']
        
        # Check if user exists
        if users_collection.find_one({'email': data['email']}):
            return jsonify({'error': 'User already exists'}), 409
        
        # Create user
        user = {
            'email': data['email'],
            'password': generate_password_hash(data['password']),
            'first_name': data.get('first_name', ''),
            'last_name': data.get('last_name', ''),
            'role': data.get('role', 'student'),  # 'teacher', 'student', 'admin'
            'department': data.get('department'),
            'subject': data.get('subject'),
            'created_at': datetime.utcnow(),
            'is_active': True
        }
        
        result = users_collection.insert_one(user)
        user_id = str(result.inserted_id)
        
        # Generate tokens
        access_token = create_access_token(
            identity={'user_id': user_id, 'role': user['role']}
        )
        refresh_token = create_refresh_token(
            identity={'user_id': user_id, 'role': user['role']}
        )
        
        return jsonify({
            'message': 'User registered successfully',
            'user_id': user_id,
            'email': data['email'],
            'role': user['role'],
            'access_token': access_token,
            'refresh_token': refresh_token
        }), 201
        
    except PyMongoError as e:
        logger.error(f"Signup database error: {str(e)}")
        return jsonify({'error': 'Database unavailable. Check MongoDB connection.'}), 503
    except Exception as e:
        logger.error(f"Signup error: {str(e)}")
        return jsonify({'error': 'Signup failed'}), 500


@auth_bp.route('/login', methods=['POST'])
def login():
    """Login user"""
    try:
        data = request.get_json()
        
        if not data or not data.get('email') or not data.get('password'):
            return jsonify({'error': 'Missing email or password'}), 400
        
        db = get_db()
        users_collection = db['users']
        
        user = users_collection.find_one({'email': data['email']})
        
        if not user or not check_password_hash(user['password'], data['password']):
            return jsonify({'error': 'Invalid credentials'}), 401
        
        user_id = str(user['_id'])
        
        # Generate tokens
        access_token = create_access_token(
            identity={'user_id': user_id, 'role': user['role']}
        )
        refresh_token = create_refresh_token(
            identity={'user_id': user_id, 'role': user['role']}
        )
        
        return jsonify({
            'message': 'Login successful',
            'user_id': user_id,
            'email': user['email'],
            'role': user['role'],
            'first_name': user.get('first_name'),
            'access_token': access_token,
            'refresh_token': refresh_token
        }), 200
        
    except PyMongoError as e:
        logger.error(f"Login database error: {str(e)}")
        return jsonify({'error': 'Database unavailable. Check MongoDB connection.'}), 503
    except Exception as e:
        logger.error(f"Login error: {str(e)}")
        return jsonify({'error': 'Login failed'}), 500


@auth_bp.route('/profile', methods=['GET'])
def get_profile():
    """Get user profile"""
    try:
        user_id = request.args.get('user_id')
        
        if not user_id:
            return jsonify({'error': 'User ID required'}), 400
        
        db = get_db()
        users_collection = db['users']
        
        from bson import ObjectId
        user = users_collection.find_one({'_id': ObjectId(user_id)})
        
        if not user:
            return jsonify({'error': 'User not found'}), 404
        
        # Remove password from response
        user.pop('password')
        user['_id'] = str(user['_id'])
        
        return jsonify(user), 200
        
    except Exception as e:
        logger.error(f"Get profile error: {str(e)}")
        return jsonify({'error': 'Failed to get profile'}), 500


@auth_bp.route('/profile', methods=['PUT'])
def update_profile():
    """Update user profile"""
    try:
        user_id = request.args.get('user_id')
        data = request.get_json()
        
        if not user_id:
            return jsonify({'error': 'User ID required'}), 400
        
        db = get_db()
        users_collection = db['users']
        
        from bson import ObjectId
        
        # Only allow updating certain fields
        allowed_fields = {'first_name', 'last_name', 'department', 'subject'}
        update_data = {k: v for k, v in data.items() if k in allowed_fields}
        update_data['updated_at'] = datetime.utcnow()
        
        result = users_collection.update_one(
            {'_id': ObjectId(user_id)},
            {'$set': update_data}
        )
        
        if result.matched_count == 0:
            return jsonify({'error': 'User not found'}), 404
        
        return jsonify({'message': 'Profile updated successfully'}), 200
        
    except Exception as e:
        logger.error(f"Update profile error: {str(e)}")
        return jsonify({'error': 'Failed to update profile'}), 500
