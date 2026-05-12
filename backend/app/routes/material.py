"""
File upload and material routes
"""

from flask import Blueprint, request, jsonify, current_app
from werkzeug.utils import secure_filename
from pymongo import MongoClient
from bson import ObjectId
from datetime import datetime
import os
import logging
from app.services.document_processor import DocumentProcessor
from app.utils.helpers import allowed_file, ensure_upload_folder, get_file_size_mb

material_bp = Blueprint('material', __name__, url_prefix='/api/material')
logger = logging.getLogger(__name__)


def get_db():
    """Get MongoDB connection"""
    client = MongoClient('mongodb://localhost:27017/')
    return client['edumind_ai']


@material_bp.route('/upload', methods=['POST'])
def upload_material():
    """Upload study material"""
    try:
        ensure_upload_folder()
        
        if 'file' not in request.files:
            return jsonify({'error': 'No file provided'}), 400
        
        file = request.files['file']
        teacher_id = request.form.get('teacher_id')
        subject = request.form.get('subject')
        title = request.form.get('title')
        
        if not teacher_id or not subject:
            return jsonify({'error': 'Missing required fields'}), 400
        
        if file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        
        if not allowed_file(file.filename):
            return jsonify({'error': 'File type not allowed'}), 400
        
        filename = secure_filename(file.filename)
        timestamp = datetime.utcnow().strftime('%Y%m%d_%H%M%S_')
        filename = timestamp + filename
        filepath = os.path.join('./uploads', filename)
        
        file.save(filepath)
        file_size = get_file_size_mb(filepath)
        
        # Extract text from file
        extracted_text = DocumentProcessor.extract_text_from_file(filepath)
        
        if not extracted_text:
            os.remove(filepath)
            return jsonify({'error': 'Failed to process file'}), 400
        
        # Save to MongoDB
        db = get_db()
        materials_collection = db['study_materials']
        
        material = {
            'teacher_id': ObjectId(teacher_id),
            'subject': subject,
            'title': title or filename,
            'file_type': filename.split('.')[-1].lower(),
            'file_path': filepath,
            'file_name': filename,
            'file_size_mb': file_size,
            'created_at': datetime.utcnow(),
            'extracted_text': extracted_text,
            'is_processed': False
        }
        
        result = materials_collection.insert_one(material)
        material_id = str(result.inserted_id)
        
        return jsonify({
            'message': 'File uploaded successfully',
            'material_id': material_id,
            'file_size_mb': file_size,
            'text_extracted': len(extracted_text) > 0
        }), 201
        
    except Exception as e:
        logger.error(f"Upload error: {str(e)}")
        return jsonify({'error': 'Upload failed'}), 500


@material_bp.route('/list/<teacher_id>', methods=['GET'])
def list_materials(teacher_id):
    """List materials uploaded by teacher"""
    try:
        db = get_db()
        materials_collection = db['study_materials']
        
        materials = list(materials_collection.find(
            {'teacher_id': ObjectId(teacher_id)}
        ).sort('created_at', -1))
        
        # Convert ObjectId to string
        for material in materials:
            material['_id'] = str(material['_id'])
            material['teacher_id'] = str(material['teacher_id'])
            material.pop('extracted_text', None)  # Don't send full text
        
        return jsonify({
            'materials': materials,
            'count': len(materials)
        }), 200
        
    except Exception as e:
        logger.error(f"List materials error: {str(e)}")
        return jsonify({'error': 'Failed to list materials'}), 500


@material_bp.route('/<material_id>', methods=['GET'])
def get_material(material_id):
    """Get material details"""
    try:
        db = get_db()
        materials_collection = db['study_materials']
        
        material = materials_collection.find_one({'_id': ObjectId(material_id)})
        
        if not material:
            return jsonify({'error': 'Material not found'}), 404
        
        material['_id'] = str(material['_id'])
        material['teacher_id'] = str(material['teacher_id'])
        
        return jsonify(material), 200
        
    except Exception as e:
        logger.error(f"Get material error: {str(e)}")
        return jsonify({'error': 'Failed to get material'}), 500


@material_bp.route('/<material_id>', methods=['DELETE'])
def delete_material(material_id):
    """Delete material"""
    try:
        db = get_db()
        materials_collection = db['study_materials']
        
        material = materials_collection.find_one({'_id': ObjectId(material_id)})
        
        if not material:
            return jsonify({'error': 'Material not found'}), 404
        
        # Delete file
        if os.path.exists(material['file_path']):
            os.remove(material['file_path'])
        
        # Delete from database
        materials_collection.delete_one({'_id': ObjectId(material_id)})
        
        return jsonify({'message': 'Material deleted successfully'}), 200
        
    except Exception as e:
        logger.error(f"Delete material error: {str(e)}")
        return jsonify({'error': 'Failed to delete material'}), 500
