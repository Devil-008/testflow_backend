from flask import Flask
from flask_cors import CORS
from app.config import Config
from app.extensions import db
from app.routes import health_bp, task_bp


def create_app(config_class=Config):
    """Application factory for TaskFlow backend."""
    app = Flask(__name__)
    app.config.from_object(config_class)

    CORS(app)
    db.init_app(app)

    app.register_blueprint(health_bp)
    app.register_blueprint(task_bp)

    with app.app_context():
        db.create_all()

    return app
