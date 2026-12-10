import pytest
from app import create_app
from app.extensions import db
from app.models.user import User
from app.models.subject import Subject
from app.models.note import Note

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
        user = User(name='Notes Student', email='notes@college.edu')
        user.set_password('password123')
        db.session.add(user)
        db.session.commit()
    
    client.post('/auth/login', data={
        'email': 'notes@college.edu',
        'password': 'password123'
    }, follow_redirects=True)
    return client

@pytest.fixture
def second_auth_client(client, app):
    with app.app_context():
        user = User(name='Second Student', email='second@college.edu')
        user.set_password('password123')
        db.session.add(user)
        db.session.commit()
    
    client.post('/auth/login', data={
        'email': 'second@college.edu',
        'password': 'password123'
    }, follow_redirects=True)
    return client

def test_unauthenticated_access(client):
    assert client.get('/notes/').status_code == 302
    assert client.get('/notes/create').status_code == 302
    assert client.get('/subjects/').status_code == 302


def test_subject_creation_and_duplicates(auth_client, app):
    response = auth_client.post('/subjects/create', data={
        'name': 'Algorithms',
        'description': 'Advanced algorithms'
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b'Algorithms' in response.data

    response = auth_client.post('/subjects/create', data={
        'name': 'algorithms',
        'description': 'Duplicate test'
    }, follow_redirects=True)
    assert b'You already have a subject with this name' in response.data

def test_different_users_same_subject_name(client, app):
    with app.app_context():
        u1 = User(name='User One', email='u1@college.edu')
        u1.set_password('pass123')
        u2 = User(name='User Two', email='u2@college.edu')
        u2.set_password('pass123')
        db.session.add_all([u1, u2])
        db.session.commit()
        
    client.post('/auth/login', data={'email': 'u1@college.edu', 'password': 'pass123'})
    client.post('/subjects/create', data={'name': 'Physics'}, follow_redirects=True)
    client.get('/auth/logout', follow_redirects=True)
    
    client.post('/auth/login', data={'email': 'u2@college.edu', 'password': 'pass123'})
    response = client.post('/subjects/create', data={'name': 'Physics'}, follow_redirects=True)
    assert response.status_code == 200
    assert b'Physics' in response.data

def test_note_crud_and_validation(auth_client, app):
    with app.app_context():
        subj = Subject(name='Data Structures', user_id=User.query.filter_by(email='notes@college.edu').first().id)
        db.session.add(subj)
        db.session.commit()
        subj_id = subj.id

    response = auth_client.post('/notes/create', data={
        'title': 'Linked Lists',
        'content': 'Singly and doubly linked lists.',
        'subject_id': subj_id
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b'Linked Lists' in response.data

    with app.app_context():
        note = Note.query.filter_by(title='Linked Lists').first()
        note_id = note.id

    response = auth_client.get(f'/notes/{note_id}')
    assert response.status_code == 200
    assert b'Singly and doubly linked lists.' in response.data

    response = auth_client.post(f'/notes/{note_id}/edit', data={
        'title': 'Linked Lists Updated',
        'content': 'Updated content.',
        'subject_id': subj_id
    }, follow_redirects=True)
    assert response.status_code == 200
    assert b'Linked Lists Updated' in response.data

    response = auth_client.post(f'/notes/{note_id}/delete', follow_redirects=True)
    assert response.status_code == 200
    with app.app_context():
        assert Note.query.get(note_id) is None

def test_note_search_and_filtering(auth_client, app):
    with app.app_context():
        u = User.query.filter_by(email='notes@college.edu').first()
        s1 = Subject(name='Math', user_id=u.id)
        s2 = Subject(name='History', user_id=u.id)
        db.session.add_all([s1, s2])
        db.session.commit()
        
        n1 = Note(title='Algebra Formulas', content='Quadratic equation notes', user_id=u.id, subject_id=s1.id)
        n2 = Note(title='World War II', content='Historical timeline and major battles', user_id=u.id, subject_id=s2.id)
        n3 = Note(title='General Study', content='Algebra practice questions', user_id=u.id, subject_id=None)
        db.session.add_all([n1, n2, n3])
        db.session.commit()

    response = auth_client.get('/notes/?q=Algebra')
    assert b'Algebra Formulas' in response.data
    assert b'World War II' not in response.data

    response = auth_client.get('/notes/?q=timeline')
    assert b'World War II' in response.data

    with app.app_context():
        math_id = Subject.query.filter_by(name='Math').first().id
    response = auth_client.get(f'/notes/?subject_id={math_id}')
    assert b'Algebra Formulas' in response.data

    response = auth_client.get('/notes/?subject_id=-1')
    assert b'General Study' in response.data

def test_subject_deletion_preserves_notes(auth_client, app):
    with app.app_context():
        u = User.query.filter_by(email='notes@college.edu').first()
        s = Subject(name='Temporary Subject', user_id=u.id)
        db.session.add(s)
        db.session.commit()
        s_id = s.id
        
        n = Note(title='Orphan Note', content='Testing subject deletion', user_id=u.id, subject_id=s_id)
        db.session.add(n)
        db.session.commit()
        n_id = n.id

    response = auth_client.post(f'/subjects/{s_id}/delete', follow_redirects=True)
    assert response.status_code == 200
    assert b'Subject deleted successfully' in response.data

    with app.app_context():
        note = Note.query.get(n_id)
        assert note is not None
        assert note.subject_id is None

def test_security_ownership_isolation(client, app):
    with app.app_context():
        u1 = User(name='User One', email='u1@college.edu')
        u1.set_password('pass123')
        u2 = User(name='User Two', email='u2@college.edu')
        u2.set_password('pass123')
        db.session.add_all([u1, u2])
        db.session.commit()
        u1_id = u1.id
        
        s1 = Subject(name="User1 Subject", user_id=u1_id)
        db.session.add(s1)
        db.session.commit()
        n1 = Note(title="User1 Note", content="Secret content", user_id=u1_id, subject_id=s1.id)
        db.session.add(n1)
        db.session.commit()
        n1_id = n1.id
        s1_id = s1.id

    # Login as User 2
    client.post('/auth/login', data={'email': 'u2@college.edu', 'password': 'pass123'}, follow_redirects=True)

    response = client.get(f'/notes/{n1_id}')
    assert response.status_code == 404

    response = client.get(f'/notes/{n1_id}/edit')
    assert response.status_code == 404

    response = client.post(f'/notes/{n1_id}/delete', follow_redirects=True)
    assert response.status_code == 404

    response = client.get(f'/subjects/{s1_id}/edit')
    assert response.status_code == 404


