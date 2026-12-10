from flask import Blueprint, render_template, redirect, url_for, flash, request, abort
from flask_login import login_required, current_user
from app.extensions import db
from app.models.summary import Summary
from app.models.note import Note
from app.forms.summariser import SummaryForm
from app.services.gemini_service import generate_summary, GeminiError

summariser_bp = Blueprint('summariser', __name__, url_prefix='/summariser')

@summariser_bp.route('/', methods=['GET', 'POST'])
@login_required
def index():
    form = SummaryForm()
    
    user_notes = Note.query.filter_by(user_id=current_user.id).order_by(Note.title).all()
    notes_dict = {n.id: {'title': n.title, 'content': n.content} for n in user_notes}

    note_id_param = request.args.get('note_id', type=int)
    if note_id_param and request.method == 'GET':
        note = Note.query.get_or_404(note_id_param)
        if note.user_id != current_user.id:
            abort(403)
        form.note_id.data = note.id
        form.source_text.data = note.content
        if not form.title.data:
            form.title.data = f"Summary of {note.title}"

    if form.validate_on_submit():
        source_text = form.source_text.data.strip()
        detail_level = form.detail_level.data
        note_id = form.note_id.data if form.note_id.data and form.note_id.data != 0 else None
        
        if note_id:
            note = Note.query.get(note_id)
            if not note or note.user_id != current_user.id:
                flash("Selected note is invalid or unauthorized.", "danger")
                return render_template('summariser/index.html', title='AI Summariser', active_page='summariser', form=form, notes_dict=notes_dict)

        title = form.title.data.strip() if form.title.data else None
        if not title:
            if note_id:
                note_obj = Note.query.get(note_id)
                title = f"Summary: {note_obj.title}" if note_obj else "Study Summary"
            else:
                words = source_text.split()
                snippet = " ".join(words[:6])
                title = f"Summary: {snippet}..." if len(words) > 6 else f"Summary: {snippet}"

        try:
            summary_text = generate_summary(source_text, detail_level=detail_level)
            
            summary = Summary(
                user_id=current_user.id,
                note_id=note_id,
                title=title,
                source_text=source_text,
                summary_text=summary_text,
                detail_level=detail_level
            )
            db.session.add(summary)
            db.session.commit()
            
            flash("Summary generated and saved successfully!", "success")
            return redirect(url_for('summariser.view_summary', summary_id=summary.id))

        except GeminiError as e:
            flash(str(e), "danger")
        except Exception as e:
            flash(f"An unexpected error occurred during summarisation: {str(e)}", "danger")

    return render_template('summariser/index.html', title='AI Summariser', active_page='summariser', form=form, notes_dict=notes_dict)


@summariser_bp.route('/history', methods=['GET'])
@login_required
def history():
    page = request.args.get('page', 1, type=int)
    summaries = Summary.query.filter_by(user_id=current_user.id)\
        .order_by(Summary.created_at.desc())\
        .paginate(page=page, per_page=10, error_out=False)
    
    return render_template('summariser/history.html', title='Summary History', active_page='summariser', summaries=summaries)

@summariser_bp.route('/<int:summary_id>', methods=['GET'])
@login_required
def view_summary(summary_id):
    summary = Summary.query.get_or_404(summary_id)
    if summary.user_id != current_user.id:
        abort(403)
        
    return render_template('summariser/view.html', title=summary.title, active_page='summariser', summary=summary)

@summariser_bp.route('/<int:summary_id>/delete', methods=['POST'])
@login_required
def delete_summary(summary_id):
    summary = Summary.query.get_or_404(summary_id)
    if summary.user_id != current_user.id:
        abort(403)
        
    db.session.delete(summary)
    db.session.commit()
    flash("Summary deleted successfully.", "success")
    return redirect(url_for('summariser.history'))
