from flask import jsonify

def api_response(status_code, is_success, message, data=None):
    return jsonify({
        'status_code': status_code,
        'is_success': is_success,
        'message': message,
        'data': data
    }), status_code