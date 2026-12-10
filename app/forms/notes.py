from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SelectField, SubmitField
from wtforms.validators import DataRequired, Length
from flask_login import current_user
from app.models.subject import Subject

class SubjectForm(FlaskForm):
    name = StringField('Subject Name', validators=[DataRequired(), Length(min=1, max=100)])
    description = TextAreaField('Description (Optional)', validators=[Length(max=500)])
    submit = SubmitField('Save Subject')

    def __init__(self, original_name=None, *args, **kwargs):
        super(SubjectForm, self).__init__(*args, **kwargs)
        self.original_name = original_name

    def validate_name(self, name):
        normalized_name = name.data.lower().strip()
        if self.original_name and normalized_name == self.original_name.lower().strip():
            return
        existing = Subject.query.filter_by(user_id=current_user.id).all()
        for subj in existing:
            if subj.name.lower().strip() == normalized_name:
                from wtforms.validators import ValidationError
                raise ValidationError('You already have a subject with this name. Choose a unique name.')

class NoteForm(FlaskForm):
    title = StringField('Note Title', validators=[DataRequired(), Length(min=1, max=200)])
    content = TextAreaField('Note Content', validators=[DataRequired()])
    subject_id = SelectField('Subject', coerce=int, validators=[])
    submit = SubmitField('Save Note')

    def __init__(self, *args, **kwargs):
        super(NoteForm, self).__init__(*args, **kwargs)
        # Populate subject choices for the current user
        subjects = Subject.query.filter_by(user_id=current_user.id).order_by(Subject.name).all()
        self.subject_id.choices = [(0, '-- No Subject --')] + [(s.id, s.name) for s in subjects]
