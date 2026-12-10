import os

path = 'study-ai/app/templates/tutor/chat.html'

part1 = '''{% extends "base.html" %}
{% block extra_css %}
<style>
    #tutor-wrap { height: calc(100vh - 140px); display: flex; flex-direction: column; position: relative; }
    @media (min-width: 768px) {
        #tutor-wrap { flex-direction: row; }
        #chat-sidebar { width: 280px; display: flex !important; flex-shrink: 0; }
    }
    #chat-content { flex-grow: 1; display: flex; flex-direction: column; background: #fff; min-width: 0; }
    #chat-msgs { flex-grow: 1; overflow-y: auto; padding: 1.5rem; }
    #chat-composer { border-top: 1px solid #dee2e6; padding: 1rem; background: #fff; }
</style>
{% endblock %}
{% block content %}
<div class="container-fluid px-0" id="tutor-container">
    <div class="row g-0" id="tutor-wrap">
        <!-- Desktop Sidebar (Hidden on mobile) -->
        <div class="border-end bg-light d-none d-md-flex flex-column" id="chat-sidebar">
            <div class="p-3 border-bottom bg-white">
                <form action="{{ url_for('tutor.new_chat') }}" method="POST" class="d-grid">
                    <input type="hidden" name="csrf_token" value="{{ csrf_token() }}">
                    <button type="submit" class="btn btn-primary rounded-pill fw-bold py-2"><i class="bi bi-chat-plus me-1"></i> New Chat</button>
                </form>
            </div>
            <div class="flex-grow-1 overflow-auto p-2">
                {% for conv in conversations %}
                    <div class="d-flex align-items-center justify-content-between p-2 rounded-3 mb-1 {% if active_conversation and active_conversation.id == conv.id %}bg-primary bg-opacity-10 text-primary fw-semibold{% else %}hover-light{% endif %}" style="cursor: pointer;" onclick="if(event.target.tagName !== 'I' && event.target.tagName !== 'BUTTON') window.location.href='{{ url_for('tutor.chat', conversation_id=conv.id) }}'">
                        <div class="text-truncate flex-grow-1 pe-2"><i class="bi bi-chat-left-text me-2"></i>{{ conv.title }}</div>
                        {% if active_conversation and active_conversation.id == conv.id %}
                        <div class="d-flex gap-1">
                            <button type="button" class="btn btn-sm btn-link p-0 text-primary" data-bs-toggle="modal" data-bs-target="#renameModal" title="Rename"><i class="bi bi-pencil-square"></i></button>
                            <button type="button" class="btn btn-sm btn-link p-0 text-danger" data-bs-toggle="modal" data-bs-target="#deleteModal" title="Delete"><i class="bi bi-trash"></i></button>
                        </div>
                        {% endif %}
                    </div>
                {% endfor %}
            </div>
        </div>
'''

part2 = '''
        <!-- Chat Main Area (Opens Directly on Mobile & Desktop) -->
        <div class="d-flex flex-column" id="chat-content">
            <!-- Chat Header Toolbar (Mobile History button + Title/Actions) -->
            <div class="p-3 border-bottom bg-white d-flex align-items-center justify-content-between flex-wrap gap-2">
                <div class="d-flex align-items-center gap-2">
                    <button class="btn btn-sm btn-outline-secondary d-md-none" type="button" data-bs-toggle="offcanvas" data-bs-target="#historyOffcanvas" aria-controls="historyOffcanvas">
                        <i class="bi bi-clock-history me-1"></i> History
                    </button>
                    <h5 class="mb-0 fw-bold text-dark text-truncate" style="max-width: 250px;">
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

            <!-- Messages Area -->
            <div id="chat-msgs">
                {% if active_conversation and active_conversation.messages %}
                    {% for msg in active_conversation.messages %}
                        <div class="d-flex mb-4 {% if msg.role == 'user' %}justify-content-end{% else %}justify-content-start{% endif %}">
                            <div class="card border-0 rounded-4 shadow-sm py-2 px-3 {% if msg.role == 'user' %}bg-primary text-white{% else %}bg-light text-dark{% endif %}" style="max-width: 80%;">
                                <div class="small fw-semibold mb-1 opacity-75">{% if msg.role == 'user' %}You{% else %}AI Tutor{% endif %}</div>
                                <div style="white-space: pre-wrap; word-break: break-word;">{{ msg.content }}</div>
                            </div>
                        </div>
                    {% endfor %}
                {% elif active_conversation %}
                    <div class="text-center py-5 my-auto">
                        <i class="bi bi-mortarboard-fill text-primary display-4 mb-3"></i>
                        <h3 class="fw-bold">Meet your AI Academic Tutor</h3>
                        <p class="text-muted">Ask questions about math, computer science, programming, science, and more!</p>
                    </div>
                {% endif %}
                <div id="aiIndicator" class="d-flex mb-4 d-none">
                    <div class="card border-0 rounded-4 shadow-sm py-2 px-3 bg-light text-dark">
                        <div class="small fw-semibold mb-1">AI Tutor</div>
                        <div><span class="spinner-grow spinner-grow-sm text-primary me-1" role="status"></span> Thinking...</div>
                    </div>
                </div>
            </div>

            <!-- Message Composer -->
            <div id="chat-composer">
                {% if active_conversation %}
                    <form action="{{ url_for('tutor.chat', conversation_id=active_conversation.id) }}" method="POST" id="tutorForm">
                        {{ form.hidden_tag() }}
                        <div class="input-group">
                            {{ form.message(class="form-control rounded-start-pill py-2 px-3", id="messageInput", placeholder="Ask me anything about your studies...", autocomplete="off") }}
                            <button type="submit" class="btn btn-primary rounded-end-pill px-4" id="sendBtn" title="Send message"><i class="bi bi-send-fill"></i></button>
                        </div>
                    </form>
                {% endif %}
            </div>
        </div>
    </div>
</div>
'''

part3 = '''
<!-- Mobile History Offcanvas Drawer -->
<div class="offcanvas offcanvas-start" tabindex="-1" id="historyOffcanvas" aria-labelledby="historyOffcanvasLabel">
    <div class="offcanvas-header border-bottom">
        <h5 class="offcanvas-title fw-bold" id="historyOffcanvasLabel"><i class="bi bi-clock-history me-2 text-primary"></i> Chat History</h5>
        <button type="button" class="btn-close" data-bs-dismiss="offcanvas" aria-label="Close"></button>
    </div>
    <div class="offcanvas-body p-2">
        <div class="mb-3">
            <form action="{{ url_for('tutor.new_chat') }}" method="POST" class="d-grid">
                <input type="hidden" name="csrf_token" value="{{ csrf_token() }}">
                <button type="submit" class="btn btn-primary rounded-pill fw-bold py-2"><i class="bi bi-chat-plus me-1"></i> New Chat</button>
            </form>
        </div>
        <div class="list-group list-group-flush">
            {% for conv in conversations %}
                <a href="{{ url_for('tutor.chat', conversation_id=conv.id) }}" class="list-group-item list-group-item-action rounded-3 mb-1 border-0 {% if active_conversation and active_conversation.id == conv.id %}bg-primary bg-opacity-10 text-primary fw-semibold{% endif %}">
                    <div class="text-truncate"><i class="bi bi-chat-left-text me-2"></i>{{ conv.title }}</div>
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
'''

with open(path, 'w') as f:
    f.write(part1 + part2 + part3)

print("Successfully wrote chat.html via write_chat.py")
