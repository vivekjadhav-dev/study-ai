from datetime import datetime
from flask_login import UserMixin
from werkzeug.security import generate_password_hash, check_password_hash
from app.extensions import db

class User(UserMixin, db.Model):
    __tablename__ = 'users'

    id = db.Column(db.Integer, primary_key=True)
    first_name = db.Column(db.String(50), nullable=True)
    last_name = db.Column(db.String(50), nullable=True)
    name = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False, index=True)
    password_hash = db.Column(db.String(256), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    updated_at = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)

    # Relationships
    subjects = db.relationship('Subject', backref='user', lazy=True, cascade='all, delete-orphan')
    notes = db.relationship('Note', backref='user', lazy=True, cascade='all, delete-orphan')
    conversations = db.relationship('Conversation', backref='user', lazy=True, cascade='all, delete-orphan')

    def __init__(self, **kwargs):
        if 'name' in kwargs and ('first_name' not in kwargs or 'last_name' not in kwargs):
            parts = kwargs['name'].strip().split(maxsplit=1)
            if 'first_name' not in kwargs:
                kwargs['first_name'] = parts[0] if parts else 'User'
            if 'last_name' not in kwargs:
                kwargs['last_name'] = parts[1] if len(parts) > 1 else 'Student'
        elif 'first_name' in kwargs and 'last_name' in kwargs and 'name' not in kwargs:
            kwargs['name'] = f"{kwargs['first_name'].strip()} {kwargs['last_name'].strip()}"
        super().__init__(**kwargs)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

    def __repr__(self):
        return f'<User {self.email}>'
