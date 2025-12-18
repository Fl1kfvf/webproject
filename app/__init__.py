from flask import Flask
from flask_login import LoginManager
from .extensions import db

login_manager = LoginManager()

#Загрузка пользователя

@login_manager.user_loader
def load_user(user_id):
    from .models import User
    return User.query.get(int(user_id))

#безопасность БД

def create_app():
    app = Flask(__name__)
    app.config['SECRET_KEY'] = 'your-secret-key'
    app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///tasknote.db'
    app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

    db.init_app(app)
    login_manager.init_app(app)
    login_manager.login_view = 'main.index'

    with app.app_context():
        from .models import User, Note
        db.create_all()
        if not User.query.filter_by(email='admin@example.com').first():
            from werkzeug.security import generate_password_hash
            admin = User(email='admin@example.com', name='Admin', is_admin=True)
            admin.password_hash = generate_password_hash('admin')
            db.session.add(admin)
            db.session.commit()

    from .main import main_bp
    from .auth import auth_bp
    from .api import api_bp

    app.register_blueprint(main_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(api_bp, url_prefix='/api')

    return app