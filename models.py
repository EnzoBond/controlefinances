from flask_sqlalchemy import SQLAlchemy
from flask_login import UserMixin

db = SQLAlchemy()

class User(UserMixin, db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(64), unique=True, nullable=False)
    email = db.Column(db.String(200), nullable=False)

class Lancador(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    type = db.Column(db.String(10))
    value = db.Column(db.Float)
    date = db.Column(db.String(10))
    descricao = db.Column(db.String(200))
    user_id = db.Column(db.Integer, db.ForeignKey('user.id'))
