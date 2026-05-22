from models import db
from models.conversation import Conversation
from models.chat_history import ChatHistory
from datetime import datetime


def create_conversation(user_id: int, title: str) -> Conversation:
    conversation = Conversation(user_id=user_id, title=title)
    db.session.add(conversation)
    db.session.commit()
    return conversation


def list_conversations(user_id: int):
    return Conversation.query.filter_by(user_id=user_id).order_by(Conversation.updated_at.desc()).all()


def get_messages_for_conversation(conversation_id: int, user_id: int):
    conversation = Conversation.query.filter_by(id=conversation_id, user_id=user_id).first()
    if conversation is None:
        return []
    return conversation.messages.order_by(ChatHistory.created_at.asc()).all()


def add_message_to_conversation(conversation_id: int, user_id: int, role: str, content: str):
    conversation = Conversation.query.filter_by(id=conversation_id, user_id=user_id).first()
    if conversation is None:
        return None

    message = ChatHistory(
        conversation_id=conversation_id,
        user_id=user_id,
        role=role,
        content=content,
        created_at=datetime.utcnow(),
    )
    db.session.add(message)
    conversation.updated_at = datetime.utcnow()
    db.session.commit()
    return message
