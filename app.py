from flask import Flask, render_template, request, redirect, url_for
from models import db, User, Lancador
from flask_login import LoginManager, lgin, login_user, login_required, logout_user, current_user
from werkzeug.security import generate_password_hash, check_password_hash
import pandas as pd

app = Flask(__name__)

app.config['SECRET_KEY'] = '123456'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'

db.init_app(app)

login_manager = LoginManager()
login_manager.init_app(app)
login_manager.login_view = 'login'

@login_manager.user_loader
def load_user(user_id):
    return User.query.get(int(user_id))

with app.app_context():
    db.create_all()

@app.route('/')
def home():
    return render_template('home.html')
@app.route('/dashboard')
@login_required
def index():
    lancador = Lancador().query.filter_by(user_id=current_user.id).all()

    df = pd.DataFrame([{
        "type": l.type,
        "value": l.valor
    } for l in lancador])

    total_entradas = df[df['type'] == 'entrada']['value'].sum() if not df.empty else 0
    total_saida = df[df['type'] == 'saida']['value'].sum() if not df.empty else 0
    saldo = total_saida - total_entradas

    return render_template('index.html',
                           entradas=total_entradas,
                           saidas=total_saida,
                           saldo=saldo,
                           lancador=lancador)