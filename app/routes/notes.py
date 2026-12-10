from flask import Blueprint, render_template, redirect, url_for, flash, request, abort
from flask_login import login_required, current_user
from app.extensions import db
from app.models.note import Note
from app.models.subject import Subject
from app.forms.notes import NoteForm, SubjectForm

notes_bp = Blueprint('notes', __name__, url_prefix='/notes')
subjects_bp = Blueprint('subjects', __name__, url_prefix='/subjects')

# --- Notes Routes ---

@notes_bp.route('/')
@login_required
def index():
    search_query = request.args.get('q', '').strip()
    subject_id = request.args.get('subject_id', type=int)

    query = Note.query.filter_by(user_id=current_user.id)

    if search_query:
        search_term = f"%{search_query}%"
        query = query.filter(
            db.or_(
                Note.title.ilike(search_term),
                Note.content.ilike(search_term)
            )
        )

    if subject_id:
        if subject_id == -1:
            query = query.filter(Note.subject_id == None)
        else:
            subj = Subject.query.filter_by(id=subject_id, user_id=current_user.id).first()
            if subj:
                query = query.filter(Note.subject_id == subject_id)
            else:
                abort(404)

    notes = query.order_by(Note.updated_at.desc()).all()
    subjects = Subject.query.filter_by(user_id=current_user.id).order_by(Subject.name).all()

    return render_template(
        'notes/index.html',
        title='My Notes',
        active_page='notes',
        notes=notes,
        subjects=subjects,
        search_query=search_query,
        selected_subject_id=subject_id
    )

@notes_bp.route('/create', methods=['GET', 'POST'])
@login_required
def create():
    form = NoteForm()
    if form.validate_on_submit():
        sub_id = form.subject_id.data if form.subject_id.data != 0 else None
        
        if sub_id:
            subj = Subject.query.filter_by(id=sub_id, user_id=current_user.id).first()
            if not subj:
                flash('Selected subject is invalid.', 'danger')
                return render_template('notes/create.html', title='Create Note', active_page='notes', form=form)

        note = Note(
            title=form.title.data.strip(),
            content=form.content.data.strip(),
            user_id=current_user.id,
            subject_id=sub_id
        )
        db.session.add(note)
        db.session.commit()
        flash('Note created successfully!', 'success')
        return redirect(url_for('notes.index'))

    return render_template('notes/create.html', title='Create Note', active_page='notes', form=form)

@notes_bp.route('/<int:note_id>')
@login_required
def detail(note_id):
    note = Note.query.filter_by(id=note_id, user_id=current_user.id).first_or_404()
    return render_template('notes/detail.html', title=note.title, active_page='notes', note=note)

@notes_bp.route('/<int:note_id>/edit', methods=['GET', 'POST'])
@login_required
def edit(note_id):
    note = Note.query.filter_by(id=note_id, user_id=current_user.id).first_or_404()
    form = NoteForm(obj=note)

    if request.method == 'GET':
        form.subject_id.data = note.subject_id if note.subject_id else 0

    if form.validate_on_submit():
        sub_id = form.subject_id.data if form.subject_id.data != 0 else None
        if sub_id:
            subj = Subject.query.filter_by(id=sub_id, user_id=current_user.id).first()
            if not subj:
                flash('Selected subject is invalid.', 'danger')
                return render_template('notes/edit.html', title='Edit Note', active_page='notes', form=form, note=note)

        note.title = form.title.data.strip()
        note.content = form.content.data.strip()
        note.subject_id = sub_id
        db.session.commit()
        flash('Note updated successfully!', 'success')
        return redirect(url_for('notes.detail', note_id=note.id))

    return render_template('notes/edit.html', title='Edit Note', active_page='notes', form=form, note=note)

@notes_bp.route('/<int:note_id>/delete', methods=['POST'])
@login_required
def delete(note_id):
    note = Note.query.filter_by(id=note_id, user_id=current_user.id).first_or_404()
    db.session.delete(note)
    db.session.commit()
    flash('Note deleted successfully.', 'info')
    return redirect(url_for('notes.index'))

# --- Subject Routes ---

@subjects_bp.route('/')
@login_required
def index():
    subjects = Subject.query.filter_by(user_id=current_user.id).order_by(Subject.name).all()
    form = SubjectForm()
    return render_template('subjects/index.html', title='Manage Subjects', active_page='settings', subjects=subjects, form=form)

@subjects_bp.route('/create', methods=['POST'])
@login_required
def create():
    form = SubjectForm()
    if form.validate_on_submit():
        subject = Subject(
            name=form.name.data.strip(),
            description=form.description.data.strip() if form.description.data else None,
            user_id=current_user.id
        )
        db.session.add(subject)
        db.session.commit()
        flash('Subject created successfully!', 'success')
    else:
        for error in form.name.errors:
            flash(error, 'danger')
    return redirect(url_for('subjects.index'))

@subjects_bp.route('/<int:subject_id>/edit', methods=['GET', 'POST'])
@login_required
def edit(subject_id):
    subject = Subject.query.filter_by(id=subject_id, user_id=current_user.id).first_or_404()
    form = SubjectForm(original_name=subject.name, obj=subject)

    if form.validate_on_submit():
        subject.name = form.name.data.strip()
        subject.description = form.description.data.strip() if form.description.data else None
        db.session.commit()
        flash('Subject updated successfully!', 'success')
        return redirect(url_for('subjects.index'))

    return render_template('subjects/edit.html', title='Edit Subject', active_page='settings', form=form, subject=subject)

@subjects_bp.route('/<int:subject_id>/delete', methods=['POST'])
@login_required
def delete(subject_id):
    subject = Subject.query.filter_by(id=subject_id, user_id=current_user.id).first_or_404()
    
    for note in subject.notes:
        note.subject_id = None
        
    db.session.delete(subject)
    db.session.commit()
    flash('Subject deleted successfully. Associated notes are now uncategorised.', 'info')
    return redirect(url_for('subjects.index'))

