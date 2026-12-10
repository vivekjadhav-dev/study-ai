from datetime import datetime
from app.extensions import db

class Summary(db.Model):
    __tablename__ = 'summaries'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)
    note_id = db.Column(db.Integer, db.ForeignKey('notes.id', ondelete='SET NULL'), nullable=True)
    
    title = db.Column(db.String(200), nullable=False)
    source_text = db.Column(db.Text, nullable=False)
    summary_text = db.Column(db.Text, nullable=False)
    detail_level = db.Column(db.String(20), nullable=False)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    user = db.relationship('User', backref=db.backref('summaries', lazy='dynamic'))
    note = db.relationship('Note', backref=db.backref('summaries', lazy='dynamic'))

    def __repr__(self):
        return f'<Summary {self.title}>'
