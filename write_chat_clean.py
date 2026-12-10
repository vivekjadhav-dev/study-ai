import os

path = 'study-ai/app/templates/tutor/chat.html'

part1 = """{% extends "base.html" %}
{% block main_class %}p-0 d-flex flex-column overflow-hidden{% endblock %}
{% block extra_css %}
<style>
    /* Full height flex container for AI Tutor workstation */
    #tutor-wrap {
        height: calc(100vh - 70px);
        display: flex;
        flex-direction: column;
        position: relative;
        background: #ffffff;
        overflow: hidden;
    }
    @media (min-width: 992px) {
        #tutor-wrap {
            flex-direction: row;
        }
        #chat-sidebar {
            width: 280px;
            display: flex !important;
            flex-shrink: 0;
            background: #f8fafc;
            border-right: 1px solid var(--sidebar-border);
            overflow-y: auto;
        }
    }
    @media (max-width: 991.98px) {
        #chat-sidebar {
            display: none !important;
        }
    }
    #chat-content {
        flex-grow: 1;
        display: flex;
        flex-direction: column;
        background: #ffffff;
        min-width: 0;
        height: 100%;
        overflow: hidden;
    }
    #chat-msgs {
        flex-grow: 1;
        overflow-y: auto;
        padding: 1.5rem;
        display: flex;
        flex-direction: column;
        gap: 1rem;
        background: #ffffff;
    }
    #chat-composer {
        border-top: 1px solid var(--sidebar-border);
        padding: 1rem 1.5rem;
        background: #ffffff;
        flex-shrink: 0;
    }
    .tutor-bubble {
        max-width: 75%;
        padding: 0.85rem 1.15rem;
        border-radius: 1rem;
        word-break: break-word;
        white-space: pre-wrap;
        box-shadow: 0 1px 2px rgba(0,0,0,0.05);
    }
    .tutor-bubble.user {
        background-color: var(--bs-primary);
        color: #fff;
        margin-left: auto;
        border-bottom-right-radius: 0.25rem;
    }
    .tutor-bubble.assistant {
        background-color: #f1f5f9;
        color: var(--bs-body-color);
        margin-right: auto;
        border-bottom-left-radius: 0.25rem;
    }
</style>
{% endblock %}

{% block content %}
<div class="container-fluid px-0 h-100" id="tutor-container">
    <div class="row g-0 h-100" id="tutor-wrap">
        <!-- Desktop Sidebar History Panel (Hidden on tablet/mobile) -->
        <div class="d-none d-lg-flex flex-column" id="chat-sidebar">
            <div class="p-3 border-bottom bg-white">
                <form action="{{ url_for('tutor.new_chat') }}" method="POST" class="d-grid">
                    <input type="hidden" name="csrf_token" value="{{ csrf_token() }}">
                    <button type="submit" class="btn btn-primary rounded-pill fw-bold py-2"><i class="bi bi-chat-plus me-1"></i> New Chat</button>
                </form>

part2 = """
        <!-- Main Chat Area -->
        <div class="d-flex flex-column" id="chat-content">
            <!-- Chat Header Toolbar -->
            <div class="p-3 border-bottom bg-white d-flex align-items-center justify-content-between flex-wrap gap-2 flex-shrink-0">
                <div class="d-flex align-items-center gap-2">
                    <button class="btn btn-sm btn-outline-secondary d-lg-none" type="button" data-bs-toggle="offcanvas" data-bs-target="#historyOffcanvas" aria-controls="historyOffcanvas">
                        <i class="bi bi-clock-history me-1"></i> History
                    </button>
                    <h5 class="mb-0 fw-bold text-dark text-truncate" style="max-width: 280px;">
                        {{ active_conversation.title if active_conversation else 'AI Tutor' }}
                    </h5>
                </div>
                <div class="d-flex align-items-center gap-2">
                    <form action="{{ url_for('tutor.new_chat') }}" method="POST" class="d-inline">
                        <input type="hidden" name="csrf_token" value="{{ csrf_token() }}">
                        <button type="submit" class="btn btn-sm btn-primary rounded-pill px-3 fw-semibold"><i class="bi bi-chat-plus me-1"></i> New Chat</button>
                    </form>
                    {% if active_conversation %}
                    <button type="button" class="btn btn-sm btn-outline-primary" data-bs-toggle="modal" data-bs-target="#renameModal" title="Rename Chat"><i class="bi bi-pencil-square"></i></button>
                    <button type="button" class="btn btn-sm btn-outline-danger" data-bs-toggle="modal" data-bs-target="#deleteModal" title="Delete Chat"><i class="bi bi-trash"></i></button>
                    {% endif %}
                </div>
            </div>

            <!-- Chat Messages Scroll Area -->
            <div id="chat-msgs">
                {% if active_conversation and active_conversation.messages %}
                    {% for msg in active_conversation.messages %}
                        <div class="d-flex flex-column {{ 'align-items-end' if msg.role == 'user' else 'align-items-start' }}">
                            <div class="tutor-bubble {{ 'user' if msg.role == 'user' else 'assistant' }}">
                                {{ msg.content }}
                            </div>
                            <small class="text-muted mt-1 px-1" style="font-size: 0.75rem;">{{ msg.created_at.strftime('%H:%M') }}</small>
                        </div>
                    {% endfor %}
                {% else %}
                    <div class="text-center text-muted my-auto py-5">
                        <i class="bi bi-chat-square-quote display-4 text-primary opacity-50 mb-3"></i>
                        <h4 class="fw-bold text-dark">Welcome to AI Tutor!</h4>
                        <p class="text-muted mb-4">Ask me anything about your notes, subjects, or study topics.</p>
                        <div class="d-flex justify-content-center gap-2 flex-wrap">
                            <span class="badge bg-light text-dark border p-2">“Summarise my notes on Python”</span>
                            <span class="badge bg-light text-dark border p-2">“Quiz me on Database Design”</span>
                        </div>
                    </div>
                {% endif %}
                <div id="aiIndicator" class="d-none d-flex align-items-center gap-2 text-muted fst-italic">
                    <div class="spinner-border spinner-border-sm text-primary" role="status"></div>
                    <span>AI Tutor is thinking...</span>
                </div>
            </div>

            <!-- Message Composer -->
            <div id="chat-composer">
                <form action="{{ url_for('tutor.chat', conversation_id=active_conversation.id) if active_conversation else url_for('tutor.index') }}" method="POST" id="tutorForm">
                    {{ form.hidden_tag() }}
                    <div class="input-group">
                        {{ form.message(class="form-control rounded-start-pill px-3 py-2 border-0 bg-light", id="messageInput", placeholder="Type your message here... (Press Enter to send, Shift + Enter for new line)", rows="1", style="resize: none;") }}
                        <button type="submit" class="btn btn-primary rounded-end-pill px-4 fw-semibold" id="sendBtn">
                            <i class="bi bi-send-fill me-1"></i> Send
                        </button>
                    </div>
                </form>
            </div>
        </div>
    </div>
</div>
"""

            </div>
            <div class="flex-grow-1 overflow-auto p-2">
                {% for conv in conversations %}
                    <div class="d-flex align-items-center justify-content-between p-2 rounded-3 mb-1 {% if active_conversation and active_conversation.id == conv.id %}bg-primary bg-opacity-10 text-primary fw-semibold{% else %}hover-light{% endif %}" style="cursor: pointer;" onclick="if(event.target.tagName !== 'I' && event.target.tagName !== 'BUTTON') window.location.href='{{ url_for(\'tutor.chat\', conversation_id=conv.id) }}'">
                        <div class="text-truncate flex-grow-1 pe-2"><i class="bi bi-chat-left-text me-2"></i>{{ conv.title }}</div>
                        {% if active_conversation and active_conversation.id == conv.id %}

part3 = """
<!-- Mobile/Tablet History Offcanvas Drawer -->
<div class="offcanvas offcanvas-start" tabindex="-1" id="historyOffcanvas" aria-labelledby="historyOffcanvasLabel">
    <div class="offcanvas-header border-bottom">
        <h5 class="offcanvas-title fw-bold" id="historyOffcanvasLabel"><i class="bi bi-clock-history me-2 text-primary"></i> Chat History</h5>
        <button type="button" class="btn-close" data-bs-dismiss="offcanvas" aria-label="Close"></button>
    </div>
    <div class="offcanvas-body p-3">
        <div class="mb-3">
            <form action="{{ url_for('tutor.new_chat') }}" method="POST" class="d-grid">
                <input type="hidden" name="csrf_token" value="{{ csrf_token() }}">
                <button type="submit" class="btn btn-primary rounded-pill fw-bold py-2"><i class="bi bi-chat-plus me-1"></i> New Chat</button>
            </form>
        </div>
        <div class="list-group list-group-flush">
            {% for conv in conversations %}
                <a href="{{ url_for('tutor.chat', conversation_id=conv.id) }}" class="list-group-item list-group-item-action d-flex align-items-center justify-content-between rounded-3 mb-1 {% if active_conversation and active_conversation.id == conv.id %}active{% endif %}">
                    <div class="text-truncate pe-2"><i class="bi bi-chat-left-text me-2"></i>{{ conv.title }}</div>
                    <small class="text-muted">{{ conv.updated_at.strftime('%b %d') if conv.updated_at else '' }}</small>
                </a>
            {% endfor %}
        </div>
    </div>
</div>

{% if active_conversation %}
<!-- Rename Modal -->
<div class="modal fade" id="renameModal" tabindex="-1" aria-labelledby="renameModalLabel" aria-hidden="true">
    <div class="modal-dialog">
        <div class="modal-content border-0 rounded-4 shadow">
            <div class="modal-header border-0 pb-0">
                <h5 class="modal-title fw-bold" id="renameModalLabel">Rename Conversation</h5>
                <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
            </div>
            <form action="{{ url_for('tutor.rename_chat', conversation_id=active_conversation.id) }}" method="POST">
                <div class="modal-body">
                    {{ rename_form.hidden_tag() }}
                    <div class="mb-3">
                        {{ rename_form.title.label(class="form-label small fw-semibold") }}
                        {{ rename_form.title(class="form-control rounded-3") }}
                    </div>
                </div>
                <div class="modal-footer border-0 pt-0">
                    <button type="button" class="btn btn-outline-secondary rounded-pill px-4" data-bs-dismiss="modal">Cancel</button>
                    {{ rename_form.submit(class="btn btn-primary rounded-pill px-4") }}
                </div>
            </form>
        </div>
    </div>
</div>

<!-- Delete Modal -->
<div class="modal fade" id="deleteModal" tabindex="-1" aria-labelledby="deleteModalLabel" aria-hidden="true">
    <div class="modal-dialog">
        <div class="modal-content border-0 rounded-4 shadow">
            <div class="modal-header border-0 pb-0">
                <h5 class="modal-title fw-bold text-danger" id="deleteModalLabel">Delete Conversation</h5>
                <button type="button" class="btn-close" data-bs-dismiss="modal" aria-label="Close"></button>
            </div>
            <div class="modal-body">
                <p class="text-muted mb-0">Are you sure you want to delete <strong>{{ active_conversation.title }}</strong>? This action cannot be undone.</p>
            </div>
            <div class="modal-footer border-0">
                <button type="button" class="btn btn-outline-secondary rounded-pill px-4" data-bs-dismiss="modal">Cancel</button>
                <form action="{{ url_for('tutor.delete_chat', conversation_id=active_conversation.id) }}" method="POST">
                    <input type="hidden" name="csrf_token" value="{{ csrf_token() }}">
                    <button type="submit" class="btn btn-danger rounded-pill px-4">Delete</button>
                </form>
            </div>
        </div>
    </div>
</div>
{% endif %}

<script>
    document.addEventListener('DOMContentLoaded', function() {
        const chatMsgs = document.getElementById('chat-msgs');
        const form = document.getElementById('tutorForm');
        const input = document.getElementById('messageInput');
        const sendBtn = document.getElementById('sendBtn');
        const indicator = document.getElementById('aiIndicator');

        if (chatMsgs) {
            chatMsgs.scrollTop = chatMsgs.scrollHeight;
        }

        if (input) {
            input.focus();
            input.addEventListener('keydown', e => {
                if (e.key === 'Enter' && !e.shiftKey) {
                    e.preventDefault();
                    if (input.value.trim() && (!sendBtn || !sendBtn.disabled)) {
                        if (indicator) indicator.classList.remove('d-none');
                        if (sendBtn) sendBtn.disabled = true;
                        if (form) form.submit();
                    }
                }
            });
        }

        if (form) {
            form.addEventListener('submit', () => {
                if (sendBtn) sendBtn.disabled = true;
                if (indicator) indicator.classList.remove('d-none');
            });
        }
    });
</script>
{% endblock %}
"""

with open('study-ai/app/templates/tutor/chat.html', 'w') as f:
    f.write(part1 + part2 + part3)

print("Successfully generated clean chat.html!")

                        <div class="d-flex gap-1">
                            <button type="button" class="btn btn-sm btn-link p-0 text-primary" data-bs-toggle="modal" data-bs-target="#renameModal" title="Rename"><i class="bi bi-pencil-square"></i></button>
                            <button type="button" class="btn btn-sm btn-link p-0 text-danger" data-bs-toggle="modal" data-bs-target="#deleteModal" title="Delete"><i class="bi bi-trash"></i></button>
                        </div>
                        {% endif %}
                    </div>
                {% endfor %}
            </div>
        </div>
"""
