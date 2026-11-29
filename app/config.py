import os


BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))


class Config:
    """Application configuration for TaskFlow backend."""

    SQLALCHEMY_DATABASE_URI = os.environ.get(
        'DATABASE_URL',
        f"sqlite:///{os.path.join(BASE_DIR, 'taskflow.db')}"
    )
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    TESTING = False


class TestConfig(Config):
    """Testing configuration using an in-memory SQLite database."""

    SQLALCHEMY_DATABASE_URI = 'sqlite:///:memory:'
    TESTING = True
