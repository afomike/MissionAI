from flask import Blueprint, request, jsonify
from services.auth_service import register_user, authenticate_user
from utils.validators import validate_email, validate_password, validate_username

auth_bp = Blueprint('auth', __name__, url_prefix='/api/auth')


@auth_bp.route('/register', methods=['POST'])
def register():
    payload = request.get_json(force=True, silent=True) or {}
    username = payload.get('username', '').strip()
    email = payload.get('email', '').strip().lower()
    password = payload.get('password', '')

    if not validate_username(username):
        return jsonify({'error': 'Validation failed', 'message': 'Username must be at least 3 characters.'}), 400
    if not validate_email(email):
        return jsonify({'error': 'Validation failed', 'message': 'Please provide a valid email address.'}), 400
    if not validate_password(password):
        return jsonify({'error': 'Validation failed', 'message': 'Password must be at least 8 characters.'}), 400

    user, token = register_user(username=username, email=email, password=password)
    if user is None:
        return jsonify({'error': 'Registration failed', 'message': 'Email or username already in use.'}), 409

    return jsonify({'user': user.to_dict(), 'access_token': token}), 201


@auth_bp.route('/login', methods=['POST'])
def login():
    payload = request.get_json(force=True, silent=True) or {}
    email = payload.get('email', '').strip().lower()
    password = payload.get('password', '')

    if not validate_email(email) or not password:
        return jsonify({'error': 'Validation failed', 'message': 'Email and password are required.'}), 400

    user, token = authenticate_user(email=email, password=password)
    if user is None:
        return jsonify({'error': 'Authentication failed', 'message': 'Invalid email or password.'}), 401

    return jsonify({'user': user.to_dict(), 'access_token': token}), 200
