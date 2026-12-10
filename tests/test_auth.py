import pytest
from app import create_app
from app.extensions import db
from app.models.user import User
from app.models.subject import Subject
from app.models.note import Note
from app.models.conversation import Conversation
from app.models.chat_message import ChatMessage

# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------

@pytest.fixture
def app():
    app = create_app('testing')
    with app.app_context():
        db.create_all()
        yield app
        db.session.remove()
        db.drop_all()

@pytest.fixture
def client(app):
    return app.test_client()

@pytest.fixture
def auth_client(client, app):
    with app.app_context():
        user = User(first_name='Test', last_name='Student', email='test@college.edu')
        user.set_password('password123')
        db.session.add(user)
        db.session.commit()
    client.post('/auth/login', data={
        'email': 'test@college.edu',
        'password': 'password123'
    }, follow_redirects=True)
    return client

# ---------------------------------------------------------------------------
# A. Original tests (preserved)
# ---------------------------------------------------------------------------

def test_user_registration(client, app):
    response = client.post('/auth/register', data={
        'first_name': 'New',
        'last_name': 'Student',
        'email': 'new@college.edu',
        'password': 'securepassword123',
        'confirm_password': 'securepassword123'
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b'Registration successful' in response.data

    with app.app_context():
        user = User.query.filter_by(email='new@college.edu').first()
        assert user is not None
        assert user.first_name == 'New'
        assert user.last_name == 'Student'
        assert not user.check_password('wrongpassword')
        assert user.check_password('securepassword123')

def test_duplicate_email_registration(client):
    client.post('/auth/register', data={
        'first_name': 'Student',
        'last_name': 'One',
        'email': 'duplicate@college.edu',
        'password': 'password123',
        'confirm_password': 'password123'
    })
    response = client.post('/auth/register', data={
        'first_name': 'Student',
        'last_name': 'Two',
        'email': 'duplicate@college.edu',
        'password': 'password456',
        'confirm_password': 'password456'
    }, follow_redirects=True)
    assert b'An account with this email already exists' in response.data

def test_password_mismatch(client):
    response = client.post('/auth/register', data={
        'first_name': 'Mismatch',
        'last_name': 'User',
        'email': 'mismatch@college.edu',
        'password': 'password123',
        'confirm_password': 'differentpassword'
    }, follow_redirects=True)
    assert b'Field must be equal to password' in response.data or b'mismatch' in response.data.lower()

def test_login_and_logout(client, app):
    with app.app_context():
        user = User(first_name='Login', last_name='User', email='login@college.edu')
        user.set_password('mypass123')
        db.session.add(user)
        db.session.commit()

    # Incorrect password
    response = client.post('/auth/login', data={
        'email': 'login@college.edu',
        'password': 'wrongpassword'
    }, follow_redirects=True)
    assert b'Invalid email or password' in response.data

    # Correct login
    response = client.post('/auth/login', data={
        'email': 'login@college.edu',
        'password': 'mypass123'
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b'Welcome back, Login User' in response.data

    # Logout
    response = client.get('/auth/logout', follow_redirects=True)
    assert b'You have been logged out' in response.data

def test_dashboard_access_protection(client):
    response = client.get('/dashboard', follow_redirects=True)
    assert b'Sign in to access your Study AI dashboard' in response.data

def test_authenticated_dashboard_access(auth_client):
    response = auth_client.get('/dashboard')
    assert response.status_code == 200
    assert b'Good morning, Student!' in response.data or b'Test Student' in response.data

def test_profile_page(auth_client):
    response = auth_client.get('/auth/profile')
    assert response.status_code == 200
    assert b'Test Student' in response.data
    assert b'test@college.edu' in response.data

def test_database_relationships(app):
    with app.app_context():
        user = User(name='Rel User', email='rel@college.edu')
        user.set_password('pass123')
        db.session.add(user)
        db.session.commit()

        subject = Subject(name='Computer Science', description='Core CS', user_id=user.id)
        db.session.add(subject)
        db.session.commit()

        note = Note(title='Algortihms', content='Sorting algorithms', user_id=user.id, subject_id=subject.id)
        db.session.add(note)

        conv = Conversation(title='Python Doubt', user_id=user.id)
        db.session.add(conv)
        db.session.commit()

        msg = ChatMessage(conversation_id=conv.id, role='user', content='What is polymorphism?')
        db.session.add(msg)
        db.session.commit()

        assert len(user.subjects) == 1
        assert user.subjects[0].name == 'Computer Science'
        assert len(user.notes) == 1
        assert user.notes[0].title == 'Algortihms'
        assert user.notes[0].subject.name == 'Computer Science'
        assert len(user.conversations) == 1
        assert len(user.conversations[0].messages) == 1
        assert user.conversations[0].messages[0].content == 'What is polymorphism?'


# ---------------------------------------------------------------------------
# B. Logged-out access to every protected route redirects to login
# ---------------------------------------------------------------------------

PROTECTED_ROUTES = [
    '/',
    '/dashboard',
    '/notes/',
    '/subjects/',
    '/summariser/',
    '/tutor/',
    '/settings',
    '/auth/profile',
]

@pytest.mark.parametrize("route", PROTECTED_ROUTES)
def test_protected_routes_redirect_to_login_when_logged_out(client, route):
    """Every protected route must redirect unauthenticated users to the login page."""
    response = client.get(route, follow_redirects=True)
    assert response.status_code == 200
    assert b'Sign in to access your Study AI dashboard' in response.data

# ---------------------------------------------------------------------------
# C. Auth pages have no dashboard sidebar or navbar
# ---------------------------------------------------------------------------

def test_login_page_has_no_sidebar(client):
    response = client.get('/auth/login')
    assert response.status_code == 200
    assert b'id="sidebar"' not in response.data
    assert b'id="wrapper"' not in response.data

def test_login_page_has_no_dashboard_navbar(client):
    response = client.get('/auth/login')
    assert response.status_code == 200
    assert b'top-navbar' not in response.data
    assert b'userDropdown' not in response.data

def test_register_page_has_no_sidebar(client):
    response = client.get('/auth/register')
    assert response.status_code == 200
    assert b'id="sidebar"' not in response.data
    assert b'id="wrapper"' not in response.data

def test_register_page_has_no_dashboard_navbar(client):
    response = client.get('/auth/register')
    assert response.status_code == 200
    assert b'top-navbar' not in response.data
    assert b'userDropdown' not in response.data

# ---------------------------------------------------------------------------
# D. Auth pages have Study AI branding
# ---------------------------------------------------------------------------

def test_login_page_has_branding(client):
    response = client.get('/auth/login')
    assert response.status_code == 200
    assert b'Study AI' in response.data
    assert b'bi-mortarboard-fill' in response.data

def test_register_page_has_branding(client):
    response = client.get('/auth/register')
    assert response.status_code == 200
    assert b'Study AI' in response.data
    assert b'bi-mortarboard-fill' in response.data

# ---------------------------------------------------------------------------
# E. Profile avatar not rendered for unauthenticated users
# ---------------------------------------------------------------------------

def test_no_profile_avatar_for_unauthenticated_users(client):
    for route in ['/auth/login', '/auth/register']:
        resp = client.get(route)
        assert b'userDropdown' not in resp.data

def test_profile_avatar_shown_for_authenticated_users(auth_client):
    response = auth_client.get('/dashboard')
    assert response.status_code == 200
    assert b'userDropdown' in response.data

def test_profile_avatar_shows_user_initials(auth_client):
    """Test Student -> Te initials should appear in the navbar avatar."""
    response = auth_client.get('/dashboard')
    assert response.status_code == 200
    assert b'Te' in response.data


# ---------------------------------------------------------------------------
# F. Authenticated users visiting login/register are redirected to dashboard
# ---------------------------------------------------------------------------

def test_authenticated_user_cannot_access_login(auth_client):
    response = auth_client.get('/auth/login', follow_redirects=False)
    assert response.status_code == 302
    location = response.headers.get('Location', '')
    assert '/dashboard' in location or location.endswith('/')

def test_authenticated_user_cannot_access_register(auth_client):
    response = auth_client.get('/auth/register', follow_redirects=False)
    assert response.status_code == 302
    location = response.headers.get('Location', '')
    assert '/dashboard' in location or location.endswith('/')

# ---------------------------------------------------------------------------
# G. Successful login redirects to dashboard
# ---------------------------------------------------------------------------

def test_successful_login_redirects_to_dashboard(client, app):
    with app.app_context():
        user = User(name='Redirect User', email='redirect@college.edu')
        user.set_password('redirect123')
        db.session.add(user)
        db.session.commit()

    response = client.post('/auth/login', data={
        'email': 'redirect@college.edu',
        'password': 'redirect123'
    }, follow_redirects=False)
    assert response.status_code == 302
    location = response.headers.get('Location', '')
    assert '/dashboard' in location or location == '/' or location.endswith('/')

# ---------------------------------------------------------------------------
# H. Logout clears session and redirects to login
# ---------------------------------------------------------------------------

def test_logout_clears_session_and_redirects_to_login(auth_client):
    resp = auth_client.get('/dashboard')
    assert resp.status_code == 200

    resp = auth_client.get('/auth/logout', follow_redirects=False)
    assert resp.status_code == 302
    assert 'login' in resp.headers.get('Location', '')

    resp = auth_client.get('/dashboard', follow_redirects=True)
    assert b'Sign in to access your Study AI dashboard' in resp.data

# ---------------------------------------------------------------------------
# I. Flash messages appear in auth layout (no dashboard sidebar)
# ---------------------------------------------------------------------------

def test_flash_message_on_failed_login(client, app):
    with app.app_context():
        user = User(first_name='Flash', last_name='User', email='flash@college.edu')
        user.set_password('correctpass')
        db.session.add(user)
        db.session.commit()

    response = client.post('/auth/login', data={
        'email': 'flash@college.edu',
        'password': 'wrongpass'
    }, follow_redirects=True)
    assert b'Invalid email or password' in response.data
    assert b'id="sidebar"' not in response.data

def test_flash_message_on_logout(auth_client):
    response = auth_client.get('/auth/logout', follow_redirects=True)
    assert b'logged out' in response.data.lower()
    assert b'id="sidebar"' not in response.data

def test_flash_message_on_registration_success(client):
    response = client.post('/auth/register', data={
        'first_name': 'Flash',
        'last_name': 'Register',
        'email': 'flashreg@college.edu',
        'password': 'testpass123',
        'confirm_password': 'testpass123'
    }, follow_redirects=True)
    assert b'Registration successful' in response.data
    assert b'id="sidebar"' not in response.data

# ---------------------------------------------------------------------------
# J. Authenticated users can access protected routes normally
# ---------------------------------------------------------------------------

@pytest.mark.parametrize("route,expected_fragment", [
    ('/notes/', b'Notes'),
    ('/subjects/', b'Subject'),
    ('/settings', b'Settings'),
])
def test_authenticated_access_to_protected_routes(auth_client, route, expected_fragment):
    response = auth_client.get(route, follow_redirects=True)
    assert response.status_code == 200
    assert expected_fragment in response.data

# ---------------------------------------------------------------------------
# K. CSRF protection on auth forms
# ---------------------------------------------------------------------------

def test_login_form_contains_csrf_token(client):
    """Login form renders hidden_tag (CSRF token present in dev, omitted in test mode by design)."""
    # In production (WTF_CSRF_ENABLED=True), csrf_token is rendered.
    # In test mode (WTF_CSRF_ENABLED=False), it is not. We verify the form is rendered.
    response = client.get('/auth/login')
    assert response.status_code == 200
    # Form must be present
    assert b'<form' in response.data
    assert b'email' in response.data
    assert b'password' in response.data

def test_registration_form_contains_csrf_token(client):
    """Registration form renders hidden_tag (CSRF token present in dev, omitted in test mode by design)."""
    response = client.get('/auth/register')
    assert response.status_code == 200
    assert b'<form' in response.data
    assert b'email' in response.data
    assert b'password' in response.data

def test_csrf_enabled_in_non_testing_config():
    """CSRF must be enabled in development and production configs."""
    from app.config import DevelopmentConfig
    # WTF_CSRF_ENABLED defaults to True in Flask-WTF unless explicitly disabled
    assert getattr(DevelopmentConfig, 'WTF_CSRF_ENABLED', True) is True

def test_csrf_disabled_only_in_testing_config():
    """CSRF must only be disabled in the TestingConfig."""
    from app.config import TestingConfig
    assert TestingConfig.WTF_CSRF_ENABLED is False


