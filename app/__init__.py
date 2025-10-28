from flask import Flask, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager


db = SQLAlchemy()
login_manager = LoginManager()
login_manager.login_view = "auth.login"
login_manager.login_message_category = "warning"


def create_app():
    app = Flask(__name__)
    app.config.from_mapping(
        SECRET_KEY="dev",
        SQLALCHEMY_DATABASE_URI="mysql+pymysql://root:@localhost/todo_app",
        SQLALCHEMY_TRACK_MODIFICATIONS=False,
    )

    # Kaitkan instance SQLAlchemy dan LoginManager dengan aplikasi Flask ini.
    db.init_app(app)
    login_manager.init_app(app)

    from .auth.routes import auth_bp
    from .todo.routes import todo_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(todo_bp)

    @app.route("/")
    def index():
        return redirect(url_for("todo.list_todos"))

    with app.app_context():
        from . import models  # noqa: F401

        # Buat semua tabel bila belum ada; aman untuk inisialisasi awal, migrasi tetap pakai tool khusus.
        db.create_all()

    @login_manager.user_loader
    def load_user(user_id):
        from .models import User

        return db.session.get(User, int(user_id))

    return app
