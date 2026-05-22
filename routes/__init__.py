from flask import Flask
from .auth import auth_bp
from .users import user_bp
from .documents import documents_bp
from .conversations import conversations_bp


def register_blueprints(app: Flask) -> None:
    app.register_blueprint(auth_bp)
    app.register_blueprint(user_bp)
    app.register_blueprint(documents_bp)
    app.register_blueprint(conversations_bp)
