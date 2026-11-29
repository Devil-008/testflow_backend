from flask import Blueprint, jsonify, request
from app.services.task_service import create_task, list_tasks

task_bp = Blueprint('tasks', __name__, url_prefix='/api/tasks')


@task_bp.route('', methods=['GET'])
def get_tasks():
    """List all tasks."""
    tasks = list_tasks()
    return jsonify(tasks), 200


@task_bp.route('', methods=['POST'])
def add_task():
    """Create a new task."""
    payload = request.get_json(silent=True) or {}
    try:
        task = create_task(payload)
        return jsonify(task), 201
    except ValueError as exc:
        return jsonify({'error': str(exc)}), 400
