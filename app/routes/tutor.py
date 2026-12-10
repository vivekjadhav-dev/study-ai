from flask import Blueprint, render_template, redirect, url_for, flash, request, abort, current_app
from flask_login import login_required, current_user
from app.extensions import db
from app.models.conversation import Conversation
from app.models.chat_message import ChatMessage
from app.forms.tutor import MessageForm, RenameConversationForm
from app.services.gemini_service import generate_tutor_response, GeminiError

tutor_bp = Blueprint('tutor', __name__, url_prefix='/tutor')

@tutor_bp.route('/', methods=['GET'])
@login_required
def index():
    conversations = Conversation.query.filter_by(user_id=current_user.id)\
        .order_by(Conversation.updated_at.desc()).all()
    
    empty_conv = next((c for c in conversations if not c.messages), None)
    if empty_conv:
        return redirect(url_for('tutor.chat', conversation_id=empty_conv.id))
    elif conversations:
        return redirect(url_for('tutor.chat', conversation_id=conversations[0].id))
    else:
        conv = Conversation(user_id=current_user.id, title='New Chat')
        db.session.add(conv)
        db.session.commit()
        return redirect(url_for('tutor.chat', conversation_id=conv.id))

@tutor_bp.route('/new', methods=['POST'])
@login_required
def new_chat():
    conv = Conversation(user_id=current_user.id, title='New Chat')
    db.session.add(conv)
    db.session.commit()
    return redirect(url_for('tutor.chat', conversation_id=conv.id))

@tutor_bp.route('/<int:conversation_id>', methods=['GET', 'POST'])
@login_required
def chat(conversation_id):
    conversation = Conversation.query.get_or_404(conversation_id)
    if conversation.user_id != current_user.id:
        abort(403)
        
    conversations = Conversation.query.filter_by(user_id=current_user.id)\
        .order_by(Conversation.updated_at.desc()).all()
        
    form = MessageForm()
    rename_form = RenameConversationForm(title=conversation.title)

    if form.validate_on_submit():
        user_msg_text = form.message.data.strip()
        
        # Save user message
        user_msg = ChatMessage(conversation_id=conversation.id, role='user', content=user_msg_text)
        db.session.add(user_msg)
        
        # Fetch history for context (last N messages)
        max_history = current_app_config_get('MAX_CHAT_HISTORY_SIZE', 20) if hasattr(current_app_config_get := __import__('flask').current_app.config.get, '__call__') else 20
        # Wait, let's use current_app.config.get
        max_history = current_app.config.get('MAX_CHAT_HISTORY_SIZE', 20)
        
        history_msgs = ChatMessage.query.filter_by(conversation_id=conversation.id)\
            .order_by(ChatMessage.created_at.asc()).all()
        
        # Context window limit
        context_msgs = history_msgs[-max_history:] if len(history_msgs) > max_history else history_msgs

        try:
            assistant_reply = generate_tutor_response(context_msgs, user_msg_text)
            
            assistant_msg = ChatMessage(conversation_id=conversation.id, role='assistant', content=assistant_reply)
            db.session.add(assistant_msg)
            
            # Auto update title if still default
            if conversation.title == 'New Chat':
                # use first user message snippet
                snippet = user_msg_text[:35] + ('...' if len(user_msg_text) > 35 else '')
                conversation.title = snippet
                
            conversation.updated_at = db.func.now()
            db.session.commit()
            
            return redirect(url_for('tutor.chat', conversation_id=conversation.id))

        except GeminiError as e:
            db.session.rollback()
            flash(str(e), "danger")
        except Exception as e:
            db.session.rollback()
            flash(f"An unexpected error occurred: {str(e)}", "danger")

    return render_template(
        'tutor/chat.html',
        title='AI Tutor',
        active_page='tutor',
        conversations=conversations,
        active_conversation=conversation,
        form=form,
        rename_form=rename_form
    )

@tutor_bp.route('/<int:conversation_id>/rename', methods=['POST'])
@login_required
def rename_chat(conversation_id):
    conversation = Conversation.query.get_or_404(conversation_id)
    if conversation.user_id != current_user.id:
        abort(403)
        
    form = RenameConversationForm()
    if form.validate_on_submit():
        conversation.title = form.title.data.strip()
        db.session.commit()
        flash("Conversation renamed successfully.", "success")
        
    return redirect(url_for('tutor.chat', conversation_id=conversation.id))

@tutor_bp.route('/<int:conversation_id>/delete', methods=['POST'])
@login_required
def delete_chat(conversation_id):
    conversation = Conversation.query.get_or_404(conversation_id)
    if conversation.user_id != current_user.id:
        abort(403)
        
    db.session.delete(conversation)
    db.session.commit()
    flash("Conversation deleted.", "success")
    return redirect(url_for('tutor.index'))
