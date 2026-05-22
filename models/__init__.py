from flask_sqlalchemy import SQLAlchemy

# SQLAlchemy instance shared across the application
db = SQLAlchemy()

# Import models so they register with SQLAlchemy when package is imported
from .user import User  # noqa: F401
from .uploaded_document import UploadedDocument  # noqa: F401
from .conversation import Conversation  # noqa: F401
from .chat_history import ChatHistory  # noqa: F401
