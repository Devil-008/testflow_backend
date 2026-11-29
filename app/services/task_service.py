from app.extensions import db
from app.models.task import Task


def list_tasks():
    """Return all tasks ordered from newest to oldest."""
    tasks = Task.query.order_by(Task.created_at.desc(), Task.id.desc()).all()
    return [task.to_dict() for task in tasks]


def create_task(data):
    """Validate minimal required payload and persist a new task."""
    if not isinstance(data, dict) or not data.get('title'):
        raise ValueError('Title is required')

    task = Task(
        title=str(data['title']).strip(),
        description=str(data.get('description') or '').strip(),
        status='PENDING',
    )
    db.session.add(task)
    db.session.commit()
    return task.to_dict()
