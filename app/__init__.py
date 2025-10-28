import logging

from dotenv import load_dotenv
from flask import Flask, redirect, url_for
from flask_sqlalchemy import SQLAlchemy
from flask_login import LoginManager
from flask_migrate import Migrate
from flask_limiter import Limiter
from flask_limiter.util import get_remote_address


db = SQLAlchemy()
login_manager = LoginManager()
login_manager.login_view = "auth.login"
login_manager.login_message_category = "warning"
migrate = Migrate()
limiter = Limiter(key_func=get_remote_address, default_limits=[])


def create_app():
    load_dotenv()

    app = Flask(__name__)
    from .config import get_config

    config_cls = get_config(None)
    app.config.from_object(config_cls)

    # Kaitkan instance SQLAlchemy dan LoginManager dengan aplikasi Flask ini.
    db.init_app(app)
    login_manager.init_app(app)
    migrate.init_app(app, db)
    limiter.init_app(app)

    from .auth.routes import auth_bp
    from .todo.routes import todo_bp

    app.register_blueprint(auth_bp)
    app.register_blueprint(todo_bp)

    @app.route("/")
    def index():
        return redirect(url_for("todo.list_todos"))

    with app.app_context():
        from . import models  # noqa: F401

        if app.config.get("AUTO_CREATE_DB", False):
            # Buat semua tabel bila belum ada; aman untuk inisialisasi awal, migrasi tetap pakai tool khusus.
            db.create_all()

    @login_manager.user_loader
    def load_user(user_id):
        from .models import User

        return db.session.get(User, int(user_id))

    configure_logging(app)

    return app


def configure_logging(app: Flask) -> None:
    level_name = app.config.get("LOG_LEVEL", "INFO").upper()
    level = getattr(logging, level_name, logging.INFO)
    logging.basicConfig(level=level)
    app.logger.setLevel(level)
