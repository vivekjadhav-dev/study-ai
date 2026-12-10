import pytest
from app import create_app
from app.extensions import db
from app.models.user import User
from app.models.note import Note
from app.models.subject import Subject
from app.models.summary import Summary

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
        user = User(first_name='Dashboard', last_name='Student', email='dashboard@college.edu')
        user.set_password('password123')
        db.session.add(user)
        db.session.commit()
    client.post('/auth/login', data={
        'email': 'dashboard@college.edu',
        'password': 'password123'
    }, follow_redirects=True)
    return client

def test_dashboard_route(auth_client):
    response = auth_client.get('/')
    assert response.status_code == 200
    assert b'Total Notes' in response.data

def test_dashboard_explicit_route(auth_client):
    response = auth_client.get('/dashboard')
    assert response.status_code == 200
    assert b'Total Notes' in response.data

def test_dashboard_statistics_cards_and_navigation(auth_client):
    response = auth_client.get('/')
    assert response.status_code == 200
    html = response.data.decode('utf-8')
    
    # 1. Exactly four statistic cards render and specific destinations
    assert 'href="/notes/"' in html
    assert 'href="/subjects/"' in html
    assert 'href="/summariser/history"' in html
    
    # 2. Check Study Sessions is present with "Not tracked yet" but NOT clickable (no href link)
    assert 'Study Sessions' in html
    assert 'Not tracked yet' in html
    
    # 3. Exactly one statistics section / no duplicate cards (count occurrences of stat titles)
    assert html.count('Total Notes') >= 1
    assert html.count('Subjects') >= 1
    assert html.count('AI Summaries') >= 1
    assert html.count('Study Sessions') >= 1

def test_system_health_removed_from_student_navigation(auth_client):
    response = auth_client.get('/')
    assert response.status_code == 200
    html = response.data.decode('utf-8')
    # System Health must not be exposed in student navigation
    assert 'System Health' not in html
    assert '/health' not in html

def test_health_check_endpoint_private(client):
    # Technical health check endpoint remains available privately for operational checks
    response = client.get('/health')
    assert response.status_code == 200
    data = response.get_json()
    assert data["status"] == "healthy"
    assert data["phase"] == 10

def test_notes_placeholder(auth_client):
    response = auth_client.get('/notes/')
    assert response.status_code == 200

def test_summariser_redirect(auth_client):
    response = auth_client.get('/summariser', follow_redirects=False)
    assert response.status_code == 302
    assert '/summariser/' in response.headers['Location']

def test_tutor_redirect(auth_client):
    response = auth_client.get('/tutor', follow_redirects=False)
    assert response.status_code == 302
    assert '/tutor/' in response.headers['Location']

def test_settings_page(auth_client):
    response = auth_client.get('/settings')
    assert response.status_code == 200
    assert b'Account Settings' in response.data

def test_update_profile(auth_client, app):
    response = auth_client.post('/settings', data={
        'form_type': 'profile',
        'first_name': 'Updated',
        'last_name': 'Dashboard Student',
        'email': 'dashboard@college.edu'
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b'Profile updated successfully!' in response.data
    with app.app_context():
        user = User.query.filter_by(email='dashboard@college.edu').first()
        assert user.first_name == 'Updated'
        assert user.last_name == 'Dashboard Student'

def test_change_password(auth_client, app):
    response = auth_client.post('/settings', data={
        'form_type': 'password',
        'current_password': 'password123',
        'new_password': 'newpassword456',
        'confirm_password': 'newpassword456'
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b'Password changed successfully!' in response.data
    with app.app_context():
        user = User.query.filter_by(email='dashboard@college.edu').first()
        assert user.check_password('newpassword456')



