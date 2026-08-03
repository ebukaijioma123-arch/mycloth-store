from app.extensions import db
from app.models import ContactMessage


class ContactError(Exception):
    def __init__(self, message: str, status_code: int = 400):
        super().__init__(message)
        self.message = message
        self.status_code = status_code


def submit_contact_message(data: dict) -> ContactMessage:
    name = data.get("name")
    email = data.get("email")
    message = data.get("message")

    if not name or not email or not message:
        raise ContactError("Name, email, and message are required.")

    contact = ContactMessage(
        name=name.strip(),
        email=email.strip(),
        phone=data.get("phone"),
        message=message.strip(),
    )
    db.session.add(contact)
    db.session.commit()
    return contact