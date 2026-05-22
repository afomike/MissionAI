from flask import Blueprint, jsonify, g
from utils.jwt import token_required

user_bp = Blueprint('users', __name__, url_prefix='/api/users')


@user_bp.route('/me', methods=['GET'])
@token_required
def get_current_user():
    current_user = g.current_user
    return jsonify({'user': current_user.to_dict()}), 200
