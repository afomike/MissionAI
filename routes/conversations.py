from flask import Blueprint, request, jsonify, g
from utils.jwt import token_required
from services.chat_service import (
    create_conversation,
    list_conversations,
    get_messages_for_conversation,
    add_message_to_conversation,
)

conversations_bp = Blueprint('conversations', __name__, url_prefix='/api/conversations')


@conversations_bp.route('/', methods=['GET'])
@token_required
def get_conversations():
    current_user = g.current_user
    conversations = list_conversations(current_user.id)
    return jsonify({'conversations': [conversation.to_dict() for conversation in conversations]}), 200


@conversations_bp.route('/', methods=['POST'])
@token_required
def create_new_conversation():
    payload = request.get_json(force=True, silent=True) or {}
    title = payload.get('title', '').strip() or 'New mission conversation'
    current_user = g.current_user

    conversation = create_conversation(current_user.id, title)
    return jsonify({'conversation': conversation.to_dict()}), 201


@conversations_bp.route('/<int:conversation_id>/messages', methods=['GET'])
@token_required
def get_conversation_messages(conversation_id):
    current_user = g.current_user
    messages = get_messages_for_conversation(conversation_id, current_user.id)
    return jsonify({'messages': [message.to_dict() for message in messages]}), 200


@conversations_bp.route('/<int:conversation_id>/messages', methods=['POST'])
@token_required
def post_conversation_message(conversation_id):
    payload = request.get_json(force=True, silent=True) or {}
    role = payload.get('role', 'user').strip().lower()
    content = payload.get('content', '').strip()
    current_user = g.current_user

    if role not in {'user', 'assistant', 'system'} or not content:
        return jsonify({'error': 'Validation failed', 'message': 'Role and content are required.'}), 400

    message = add_message_to_conversation(conversation_id, current_user.id, role, content)
    if message is None:
        return jsonify({'error': 'Not found', 'message': 'Conversation not found or inaccessible.'}), 404

    return jsonify({'message': message.to_dict()}), 201
