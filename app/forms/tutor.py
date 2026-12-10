from flask_wtf import FlaskForm
from wtforms import StringField, TextAreaField, SubmitField
from wtforms.validators import DataRequired, Length, ValidationError
from flask import current_app

class MessageForm(FlaskForm):
    message = TextAreaField('Ask your academic tutor...', validators=[DataRequired(message="Message cannot be empty.")])
    submit = SubmitField('Send')

    def validate_message(self, field):
        text = field.data
        if not text or not text.strip():
            raise ValidationError("Message cannot be empty or whitespace only.")
        
        max_len = current_app.config.get('MAX_CHAT_MESSAGE_LENGTH', 10000)
        if len(text) > max_len:
            raise ValidationError(f"Message is too long ({len(text)} characters). Maximum allowed length is {max_len} characters.")

class RenameConversationForm(FlaskForm):
    title = StringField('Conversation Title', validators=[DataRequired(message="Title is required."), Length(min=1, max=200)])
    submit = SubmitField('Rename')
