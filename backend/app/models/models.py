from datetime import datetime
from bson import ObjectId

class User:
    """User model for both teachers and students"""
    def __init__(self, email, password_hash, first_name, last_name, role, department=None, subject=None):
        self.email = email
        self.password_hash = password_hash
        self.first_name = first_name
        self.last_name = last_name
        self.role = role  # 'teacher', 'student', 'admin'
        self.department = department  # For teachers and students
        self.subject = subject  # For teachers
        self.created_at = datetime.utcnow()
        self.updated_at = datetime.utcnow()
        self.is_active = True

    def to_dict(self):
        return {
            'email': self.email,
            'first_name': self.first_name,
            'last_name': self.last_name,
            'role': self.role,
            'department': self.department,
            'subject': self.subject,
            'created_at': self.created_at,
            'updated_at': self.updated_at,
            'is_active': self.is_active
        }


class StudyMaterial:
    """Study material model"""
    def __init__(self, teacher_id, subject, title, file_type, file_path):
        self.teacher_id = ObjectId(teacher_id) if isinstance(teacher_id, str) else teacher_id
        self.subject = subject
        self.title = title
        self.file_type = file_type  # 'pdf', 'pptx', 'docx'
        self.file_path = file_path
        self.file_size = 0
        self.created_at = datetime.utcnow()
        self.updated_at = datetime.utcnow()
        self.extracted_text = None
        self.embeddings = None
        self.is_processed = False

    def to_dict(self):
        return {
            'teacher_id': self.teacher_id,
            'subject': self.subject,
            'title': self.title,
            'file_type': self.file_type,
            'file_path': self.file_path,
            'file_size': self.file_size,
            'created_at': self.created_at,
            'updated_at': self.updated_at,
            'extracted_text': self.extracted_text,
            'embeddings': self.embeddings,
            'is_processed': self.is_processed
        }


class Quiz:
    """Quiz model"""
    def __init__(self, teacher_id, material_id, title, subject):
        self.teacher_id = ObjectId(teacher_id) if isinstance(teacher_id, str) else teacher_id
        self.material_id = ObjectId(material_id) if isinstance(material_id, str) else material_id
        self.title = title
        self.subject = subject
        self.questions = []
        self.created_at = datetime.utcnow()
        self.updated_at = datetime.utcnow()
        self.total_marks = 0
        self.is_published = False

    def to_dict(self):
        return {
            'teacher_id': self.teacher_id,
            'material_id': self.material_id,
            'title': self.title,
            'subject': self.subject,
            'questions': self.questions,
            'created_at': self.created_at,
            'updated_at': self.updated_at,
            'total_marks': self.total_marks,
            'is_published': self.is_published
        }


class QuizAttempt:
    """Quiz attempt model for tracking student performance"""
    def __init__(self, student_id, quiz_id, material_id):
        self.student_id = ObjectId(student_id) if isinstance(student_id, str) else student_id
        self.quiz_id = ObjectId(quiz_id) if isinstance(quiz_id, str) else quiz_id
        self.material_id = ObjectId(material_id) if isinstance(material_id, str) else material_id
        self.answers = []
        self.score = 0
        self.total_marks = 0
        self.percentage = 0.0
        self.started_at = datetime.utcnow()
        self.completed_at = None
        self.time_taken = 0  # in seconds
        self.status = 'in_progress'  # 'in_progress', 'completed'

    def to_dict(self):
        return {
            'student_id': self.student_id,
            'quiz_id': self.quiz_id,
            'material_id': self.material_id,
            'answers': self.answers,
            'score': self.score,
            'total_marks': self.total_marks,
            'percentage': self.percentage,
            'started_at': self.started_at,
            'completed_at': self.completed_at,
            'time_taken': self.time_taken,
            'status': self.status
        }


class Assignment:
    """Assignment model"""
    def __init__(self, teacher_id, material_id, title, subject):
        self.teacher_id = ObjectId(teacher_id) if isinstance(teacher_id, str) else teacher_id
        self.material_id = ObjectId(material_id) if isinstance(material_id, str) else material_id
        self.title = title
        self.subject = subject
        self.questions = []
        self.created_at = datetime.utcnow()
        self.updated_at = datetime.utcnow()
        self.total_marks = 0
        self.due_date = None
        self.is_published = False

    def to_dict(self):
        return {
            'teacher_id': self.teacher_id,
            'material_id': self.material_id,
            'title': self.title,
            'subject': self.subject,
            'questions': self.questions,
            'created_at': self.created_at,
            'updated_at': self.updated_at,
            'total_marks': self.total_marks,
            'due_date': self.due_date,
            'is_published': self.is_published
        }


class Summary:
    """AI-generated summary model"""
    def __init__(self, material_id, teacher_id, title):
        self.material_id = ObjectId(material_id) if isinstance(material_id, str) else material_id
        self.teacher_id = ObjectId(teacher_id) if isinstance(teacher_id, str) else teacher_id
        self.title = title
        self.short_summary = None
        self.topic_wise_summary = {}  # topic: summary
        self.created_at = datetime.utcnow()
        self.updated_at = datetime.utcnow()

    def to_dict(self):
        return {
            'material_id': self.material_id,
            'teacher_id': self.teacher_id,
            'title': self.title,
            'short_summary': self.short_summary,
            'topic_wise_summary': self.topic_wise_summary,
            'created_at': self.created_at,
            'updated_at': self.updated_at
        }


class Department:
    """Department model"""
    def __init__(self, name, description=None):
        self.name = name
        self.description = description
        self.created_at = datetime.utcnow()
        self.updated_at = datetime.utcnow()

    def to_dict(self):
        return {
            'name': self.name,
            'description': self.description,
            'created_at': self.created_at,
            'updated_at': self.updated_at
        }
