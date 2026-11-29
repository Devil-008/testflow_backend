from app.models.task import Task
from app.extensions import db

def list_tasks():
    return [t.to_dict() for t in Task.query.all()]

def create_task(data):
    title = data.get('title', '').strip()
    description = data.get('description', '').strip()
    
    if not title:
        raise ValueError('Title is required.')
    if len(title) > 150:
        raise ValueError('Title must be 150 characters or less.')
    if len(description) > 1000:
        raise ValueError('Description must be 1000 characters or less.')
        
    new_task = Task(title=title, description=description)
    db.session.add(new_task)
    db.session.commit()
    return new_task.to_dict()