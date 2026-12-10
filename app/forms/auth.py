from flask_wtf import FlaskForm
from wtforms import StringField, PasswordField, BooleanField, SubmitField
from wtforms.validators import DataRequired, Email, Length, EqualTo, ValidationError
from flask_login import current_user
from app.models.user import User

class RegistrationForm(FlaskForm):
    first_name = StringField('First Name', validators=[DataRequired(message='First name is required.'), Length(min=1, max=50)])
    last_name = StringField('Last Name', validators=[DataRequired(message='Last name is required.'), Length(min=1, max=50)])
    email = StringField('Email Address', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired(), Length(min=6, max=100)])
    confirm_password = PasswordField('Confirm Password', validators=[DataRequired(), EqualTo('password', message='Passwords must match')])
    submit = SubmitField('Register')

    def validate_first_name(self, field):
        if not field.data or not field.data.strip():
            raise ValidationError('First name cannot be empty or whitespace only.')
        field.data = field.data.strip()

    def validate_last_name(self, field):
        if not field.data or not field.data.strip():
            raise ValidationError('Last name cannot be empty or whitespace only.')
        field.data = field.data.strip()

    def validate_email(self, email):
        normalized_email = email.data.lower().strip()
        user = User.query.filter_by(email=normalized_email).first()
        if user:
            raise ValidationError('An account with this email already exists. Please choose a different one.')

class LoginForm(FlaskForm):
    email = StringField('Email Address', validators=[DataRequired(), Email()])
    password = PasswordField('Password', validators=[DataRequired()])
    remember_me = BooleanField('Remember Me')
    submit = SubmitField('Login')

class UpdateProfileForm(FlaskForm):
    first_name = StringField('First Name', validators=[DataRequired(message='First name is required.'), Length(min=1, max=50)])
    last_name = StringField('Last Name', validators=[DataRequired(message='Last name is required.'), Length(min=1, max=50)])
    email = StringField('Email Address', validators=[DataRequired(), Email()])
    submit = SubmitField('Update Profile')

    def validate_first_name(self, field):
        if not field.data or not field.data.strip():
            raise ValidationError('First name cannot be empty or whitespace only.')
        field.data = field.data.strip()

    def validate_last_name(self, field):
        if not field.data or not field.data.strip():
            raise ValidationError('Last name cannot be empty or whitespace only.')
        field.data = field.data.strip()

    def validate_email(self, email):
        normalized_email = email.data.lower().strip()
        if normalized_email != current_user.email.lower():
            user = User.query.filter_by(email=normalized_email).first()
            if user:
                raise ValidationError('An account with this email already exists.')

class ChangePasswordForm(FlaskForm):
    current_password = PasswordField('Current Password', validators=[DataRequired()])
    new_password = PasswordField('New Password', validators=[DataRequired(), Length(min=6, max=100)])
    confirm_password = PasswordField('Confirm New Password', validators=[DataRequired(), EqualTo('new_password', message='Passwords must match')])
    submit = SubmitField('Change Password')


