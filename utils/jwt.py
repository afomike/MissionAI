from functools import wraps
from flask import request, jsonify, g
from services.auth_service import decode_token
from services.user_service import get_user_by_id


def token_required(func):
    @wraps(func)
    def decorated_function(*args, **kwargs):
        auth_header = request.headers.get('Authorization', '')
        if not auth_header or not auth_header.startswith('Bearer '):
            return jsonify({'error': 'Authentication required', 'message': 'Bearer token is missing.'}), 401

        token = auth_header.split(' ', 1)[1].strip()
        if not token:
            return jsonify({'error': 'Authentication required', 'message': 'Bearer token is missing.'}), 401

        payload = decode_token(token)
        if payload is None:
            return jsonify({'error': 'Authentication failed', 'message': 'Token is invalid or expired.'}), 401

        user = get_user_by_id(payload.get('sub'))
        if user is None:
            return jsonify({'error': 'Authentication failed', 'message': 'User not found.'}), 401

        g.current_user = user
        return func(*args, **kwargs)

    return decorated_function
