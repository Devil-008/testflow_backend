from flask import Blueprint, jsonify

health_bp = Blueprint('health', __name__, url_prefix='/api')


@health_bp.route('/health', methods=['GET'])
def health_check():
    """Return service health status."""
    return jsonify({'status': 'ok', 'service': 'taskflow-backend'}), 200
