from datetime import datetime, timezone
from app.extensions import db


class Task(db.Model):
    """SQLAlchemy model representing a TaskFlow task."""

    __tablename__ = 'tasks'

    id = db.Column(db.Integer, primary_key=True)
    title = db.Column(db.String(150), nullable=False)
    description = db.Column(db.Text, nullable=True, default='')
    status = db.Column(db.String(20), nullable=False, default='PENDING')
    created_at = db.Column(
        db.DateTime,
        nullable=False,
        default=lambda: datetime.now(timezone.utc)
    )

    def to_dict(self):
        """Serialize the Task instance into a JSON-friendly dictionary."""
        return {
            'id': self.id,
            'title': self.title,
            'description': self.description or '',
            'status': self.status,
            'created_at': self.created_at.isoformat() if self.created_at else None,
        }
