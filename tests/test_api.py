import pytest
from app import create_app
from app.models import User, Note
from app.extensions import db

@pytest.fixture
def client():
    app = create_app()
    app.config['TESTING'] = True
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///:memory:'

    with app.test_client() as client:
        with app.app_context():
            db.create_all()
            user = User(email='test@test.com', name='Test User')
            from werkzeug.security import generate_password_hash
            user.password_hash = generate_password_hash('123456')
            db.session.add(user)
            db.session.commit()
        yield client

#Проверка попытки войти пользователя

def login(client):
    client.post('/login', data={
        'email': 'test@test.com',
        'password': '123456'
    })

def test_create_note(client):
    login(client)
    rv = client.post('/api/notes', json={
        'title': 'Test Note',
        'content': 'This is a test.'
    })
    assert rv.status_code == 201
    data = rv.get_json()
    assert 'id' in data

    #Проверка заметки на сущ
    with client.application.app_context():
        note = Note.query.get(data['id'])
        assert note is not None
        assert note.title == 'Test Note'