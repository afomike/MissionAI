import os
from datetime import datetime
from werkzeug.utils import secure_filename
from config import Config
from models import db
from models.uploaded_document import UploadedDocument


def _normalize_conversation_id(conversation_id):
    if conversation_id is None:
        return None

    try:
        return int(conversation_id)
    except (TypeError, ValueError):
        return None


def create_document(user_id, filename, file_storage=None, description=None, content_type=None, size=None, conversation_id=None):
    conversation_id = _normalize_conversation_id(conversation_id)
    file_path = None
    content_type = content_type or 'application/octet-stream'
    file_size = size

    if file_storage is not None:
        storage_folder = Config.UPLOAD_FOLDER
        os.makedirs(storage_folder, exist_ok=True)

        safe_name = secure_filename(filename)
        file_path = os.path.join(storage_folder, safe_name)
        file_storage.save(file_path)

        content_type = file_storage.content_type or content_type
        file_size = os.path.getsize(file_path)

    document = UploadedDocument(
        user_id=user_id,
        conversation_id=conversation_id,
        filename=filename,
        file_path=file_path,
        content_type=content_type,
        size=file_size,
        description=description,
        uploaded_at=datetime.utcnow(),
    )
    db.session.add(document)
    db.session.commit()

    return document


def list_user_documents(user_id):
    return UploadedDocument.query.filter_by(user_id=user_id).order_by(UploadedDocument.uploaded_at.desc()).all()
