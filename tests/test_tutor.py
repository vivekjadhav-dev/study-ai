import pytest
from unittest.mock import patch
from app import create_app, db
from app.models.user import User
from app.models.conversation import Conversation
from app.models.chat_message import ChatMessage

@pytest.fixture
def app():
    app = create_app('testing')
    with app.app_context():
        db.create_all()
        user1 = User(first_name='user1', last_name='test', email='user1@test.com')
        user1.set_password('password')
        db.session.add(user1)
        user2 = User(first_name='user2', last_name='test', email='user2@test.com')
        user2.set_password('password')
        db.session.add(user2)
        db.session.commit()
        yield app
        db.drop_all()

@pytest.fixture
def client(app):
    return app.test_client()

@pytest.fixture
def auth_client(client, app):
    client.post('/auth/login', data={'email': 'user1@test.com', 'password': 'password'}, follow_redirects=True)
    return client

def test_tutor_index_redirect(auth_client):
    response = auth_client.get('/tutor/', follow_redirects=False)
    assert response.status_code == 302 # Automatically redirects to active chat conversation

def test_create_conversation(auth_client):
    response = auth_client.post('/tutor/new', follow_redirects=True)
    assert response.status_code == 200
    conv = Conversation.query.filter_by(user_id=1).first()
    assert conv is not None

@patch('app.routes.tutor.generate_tutor_response')
def test_send_message(mock_tutor, auth_client):
    mock_tutor.return_value = "Hello student!"
    auth_client.post('/tutor/new', follow_redirects=True)
    conv = Conversation.query.first()
    
    response = auth_client.post(f'/tutor/{conv.id}', data={'message': 'Hi!'}, follow_redirects=True)
    assert response.status_code == 200
    assert b"Hello student!" in response.data
    assert ChatMessage.query.filter_by(conversation_id=conv.id).count() == 2

def test_security_access(auth_client):
    # User 1 tries to access User 2's conversation
    conv = Conversation(user_id=2, title='Secret')
    db.session.add(conv)
    db.session.commit()
    
    response = auth_client.get(f'/tutor/{conv.id}', follow_redirects=True)
    assert response.status_code == 403

def test_ai_tutor_navbar_title(auth_client, app):
    auth_client.get('/tutor/', follow_redirects=True)
    conv = Conversation.query.first()
    # Rename conversation to something distinct
    auth_client.post(f'/tutor/{conv.id}/rename', data={'title': 'DistinctChatTitle'}, follow_redirects=True)
    
    response = auth_client.get(f'/tutor/{conv.id}')
    assert response.status_code == 200
    # Navbar must display "AI Tutor", not "DistinctChatTitle"
    assert b'AI Tutor' in response.data

def test_no_unnecessary_empty_conversations(auth_client, app):
    # Open /tutor/ twice when an empty conversation exists
    auth_client.get('/tutor/', follow_redirects=True)
    auth_client.get('/tutor/', follow_redirects=True)
    with app.app_context():
        count = Conversation.query.filter_by(user_id=1).count()
        # Should only have 1 conversation created, not 2
        assert count == 1

def test_initials_filter_logic(app):
    from app import create_app
    with app.app_context():
        u = User(first_name='Neel', last_name='Pawar', email='neel@test.com')
        # test app template filter
        func = app.jinja_env.filters['initials']
        assert func(u) == 'NP'
        
        u2 = User(first_name='Vivek', last_name='Jadhav', email='vj@test.com')
        assert func(u2) == 'VJ'

def test_whitespace_last_name_rejected(client):
    response = client.post('/auth/register', data={
        'first_name': 'Test',
        'last_name': '   ',
        'email': 'badname@college.edu',
        'password': 'password123',
        'confirm_password': 'password123'
    }, follow_redirects=True)
    assert b'Last name is required' in response.data


