from flask_login import UserMixin
from .extensions import db

#Модель от UserMixin

class User(UserMixin, db.Model):
    __tablename__ = 'users'  # имя - user

    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(120), unique=True, nullable=False,
                      comment="Уникальный email пользователя")
    name = db.Column(db.String(100), nullable=False)
    password_hash = db.Column(db.String(128), nullable=False)
    is_admin = db.Column(db.Boolean, default=False,
                         comment="True — администратор с полными правами")

    #Связь юзер-заметки
    notes = db.relationship('Note', backref='author', lazy=True)

#Заметки одного юзера

class Note(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(100), nullable=False,
                      comment="Заголовок заметки")
    content = db.Column(db.Text, nullable=False,
                        comment="Основное содержимое заметки")
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False)