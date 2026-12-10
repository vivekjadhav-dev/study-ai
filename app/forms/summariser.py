from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, SubmitField
from wtforms.validators import DataRequired, Length, ValidationError, Optional
from flask import current_app
from flask_login import current_user
from app.models.note import Note

class SummaryForm(FlaskForm):
    title = StringField('Summary Title (Optional)', validators=[Length(max=200)])
    source_text = TextAreaField('Study Material / Notes', validators=[DataRequired(message="Study material text is required.")])
    note_id = SelectField('Load from Saved Note (Optional)', coerce=int, default=0, validate_choice=False, validators=[Optional()])
    detail_level = SelectField('Detail Level', choices=[
        ('short', 'Short (Concise Revision)'),
        ('medium', 'Medium (Balanced)'),
        ('detailed', 'Detailed (Comprehensive)')
    ], default='medium', validators=[DataRequired()])
    submit = SubmitField('Generate Summary')

    def __init__(self, *args, **kwargs):
        super(SummaryForm, self).__init__(*args, **kwargs)
        # Populate notes choices for current user
        notes = Note.query.filter_by(user_id=current_user.id).order_by(Note.title).all()
        self.note_id.choices = [(0, '-- Select a note to load content --')] + [(n.id, n.title) for n in notes]

    def validate_source_text(self, field):
        text = field.data
        if not text or not text.strip():
            raise ValidationError("Study material cannot be empty or whitespace only.")
        
        max_len = current_app.config.get('MAX_SUMMARY_INPUT_LENGTH', 15000)
        if len(text) > max_len:
            raise ValidationError(f"Study material is too long ({len(text)} characters). Maximum allowed length is {max_len} characters. Please shorten your text.")

    def validate_detail_level(self, field):
        if field.data not in ['short', 'medium', 'detailed']:
            raise ValidationError("Invalid detail level selected.")

