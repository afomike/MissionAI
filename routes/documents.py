from flask import Blueprint, request, jsonify, g
from werkzeug.utils import secure_filename
from utils.jwt import token_required
from services.document_service import create_document, list_user_documents

ALLOWED_EXTENSIONS = {'pdf', 'txt', 'md', 'docx'}

documents_bp = Blueprint('documents', __name__, url_prefix='/api/documents')


def allowed_file(filename):
    return '.' in filename and filename.rsplit('.', 1)[1].lower() in ALLOWED_EXTENSIONS


@documents_bp.route('/', methods=['GET'])
@token_required
def get_documents():
    current_user = g.current_user
    documents = list_user_documents(current_user.id)
    return jsonify({'documents': [document.to_dict() for document in documents]}), 200


@documents_bp.route('/', methods=['POST'])
@token_required
def upload_document():
    current_user = g.current_user

    if 'file' in request.files:
        uploaded_file = request.files['file']
        if uploaded_file.filename == '':
            return jsonify({'error': 'No file selected'}), 400
        if not allowed_file(uploaded_file.filename):
            return jsonify({'error': 'File type not allowed'}), 400

        filename = secure_filename(uploaded_file.filename)
        description = request.form.get('description', '').strip() or None
        conversation_id = request.form.get('conversation_id')
        document = create_document(
            user_id=current_user.id,
            filename=filename,
            file_storage=uploaded_file,
            description=description,
            conversation_id=conversation_id
        )
        return jsonify({'document': document.to_dict()}), 201

    payload = request.get_json(force=True, silent=True) or {}
    filename = payload.get('filename', '').strip()
    description = payload.get('description', '').strip() or None
    content_type = payload.get('content_type', '').strip() or 'application/octet-stream'
    size = payload.get('size')
    conversation_id = payload.get('conversation_id')

    if not filename:
        return jsonify({'error': 'Filename is required'}), 400

    document = create_document(
        user_id=current_user.id,
        filename=filename,
        description=description,
        content_type=content_type,
        size=size,
        conversation_id=conversation_id
    )
    return jsonify({'document': document.to_dict()}), 201
