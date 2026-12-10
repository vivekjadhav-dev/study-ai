import pytest
from unittest.mock import patch, MagicMock
from app import create_app, db
from app.models.user import User
from app.models.note import Note
from app.models.summary import Summary

@pytest.fixture
def app():
    app = create_app('testing')
    with app.app_context():
        db.create_all()
        user = User(name='testuser', email='test@test.com')
        user.set_password('password')
        db.session.add(user)
        
        user2 = User(name='otheruser', email='other@test.com')
        user2.set_password('password')
        db.session.add(user2)
        
        note = Note(title='Test Note', content='Test note content.', user=user)
        db.session.add(note)
        
        note2 = Note(title='Other Note', content='Other note content.', user=user2)
        db.session.add(note2)
        
        db.session.commit()
        yield app
        db.drop_all()

@pytest.fixture
def client(app):
    return app.test_client()

@pytest.fixture
def auth_client(client, app):
    client.post('/auth/login', data={'email': 'test@test.com', 'password': 'password'}, follow_redirects=True)
    return client


@patch('app.routes.summariser.generate_summary')
def test_generate_summary_from_text(mock_generate, auth_client):
    mock_generate.return_value = "This is a structured summary."
    
    response = auth_client.post('/summariser/', data={
        'title': 'Test Summary',
        'source_text': 'This is study material.',
        'detail_level': 'medium'
    }, follow_redirects=True)
    
    assert response.status_code == 200
    assert b"Summary generated and saved successfully!" in response.data
    assert b"This is a structured summary." in response.data
    
    summary = Summary.query.filter_by(title='Test Summary').first()
    assert summary is not None
    assert summary.summary_text == "This is a structured summary."

def test_generate_summary_unauthenticated(client):
    response = client.get('/summariser/', follow_redirects=True)
    assert b"Login" in response.data # Redirected to login
    
@patch('app.routes.summariser.generate_summary')
def test_generate_summary_from_note(mock_generate, auth_client):
    mock_generate.return_value = "Summary of note."
    note = Note.query.filter_by(title='Test Note').first()
    
    response = auth_client.post('/summariser/', data={
        'note_id': note.id,
        'source_text': note.content,
        'detail_level': 'medium'
    }, follow_redirects=True)
    
    assert response.status_code == 200
    summary = Summary.query.filter_by(note_id=note.id).first()
    assert summary is not None

def test_cannot_summarise_other_user_note(auth_client):
    note2 = Note.query.filter_by(title='Other Note').first()
    
    response = auth_client.post('/summariser/', data={
        'note_id': note2.id,
        'source_text': note2.content,
        'detail_level': 'medium'
    }, follow_redirects=True)
    
    assert response.status_code == 200
    assert b"Selected note is invalid or unauthorized." in response.data

def test_delete_summary(auth_client):
    # Setup
    summary = Summary(user_id=1, title='Del Summary', source_text='Text', summary_text='Sum', detail_level='short')
    db.session.add(summary)
    db.session.commit()
    
    response = auth_client.post(f'/summariser/{summary.id}/delete', follow_redirects=True)
    assert response.status_code == 200
    assert b"Summary deleted successfully." in response.data
    assert Summary.query.get(summary.id) is None
