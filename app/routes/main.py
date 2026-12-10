from flask import Blueprint, render_template, redirect, url_for, flash, request
from flask_login import login_required, current_user
from app.extensions import db
from app.models.note import Note
from app.models.subject import Subject
from app.models.summary import Summary
from app.models.conversation import Conversation
from app.forms.auth import UpdateProfileForm, ChangePasswordForm

main_bp = Blueprint('main', __name__)

@main_bp.route('/')
@login_required
def index():
    # Retrieve user-specific stats
    total_notes = Note.query.filter_by(user_id=current_user.id).count()
    total_subjects = Subject.query.filter_by(user_id=current_user.id).count()
    total_summaries = Summary.query.filter_by(user_id=current_user.id).count()
    total_conversations = Conversation.query.filter_by(user_id=current_user.id).count()
    recent_notes = Note.query.filter_by(user_id=current_user.id).order_by(Note.updated_at.desc()).limit(3).all()
    
    return render_template(
        'dashboard/index.html', 
        title='Dashboard', 
        active_page='dashboard',
        total_notes=total_notes,
        total_subjects=total_subjects,
        total_summaries=total_summaries,
        total_conversations=total_conversations,
        recent_notes=recent_notes
    )

@main_bp.route('/dashboard')
@login_required
def dashboard():
    return index()

@main_bp.route('/summariser')
@login_required
def summariser_view():
    return redirect(url_for('summariser.index'))


@main_bp.route('/tutor')
@login_required
def tutor_view():
    return redirect(url_for('tutor.index'))


@main_bp.route('/settings', methods=['GET', 'POST'])
@login_required
def settings_view():
    profile_form = UpdateProfileForm(obj=current_user)
    password_form = ChangePasswordForm()

    if request.method == 'POST':
        form_type = request.form.get('form_type')
        if form_type == 'profile' and profile_form.validate_on_submit():
            current_user.first_name = profile_form.first_name.data.strip()
            current_user.last_name = profile_form.last_name.data.strip()
            current_user.name = f"{current_user.first_name} {current_user.last_name}"
            current_user.email = profile_form.email.data.lower().strip()
            db.session.commit()
            flash('Profile updated successfully!', 'success')
            return redirect(url_for('main.settings_view'))
        elif form_type == 'password' and password_form.validate_on_submit():
            if not current_user.check_password(password_form.current_password.data):
                flash('Incorrect current password. Please try again.', 'danger')
            else:
                current_user.set_password(password_form.new_password.data)
                db.session.commit()
                flash('Password changed successfully!', 'success')
                return redirect(url_for('main.settings_view'))

    return render_template(
        'auth/settings.html', 
        title='Account Settings', 
        active_page='settings',
        profile_form=profile_form,
        password_form=password_form
    )

@main_bp.route('/health')
def health_check():
    return {
        "status": "healthy",
        "app": "Study AI",
        "phase": 10
    }, 200




