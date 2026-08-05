from flask import Blueprint, request, jsonify
from app.services.contact_service import submit_contact_message, ContactError

contact_bp = Blueprint("contact", __name__, url_prefix="/api/contact")


@contact_bp.route("", methods=["POST"])
def send_contact_message():
    """Public: submit a contact form message."""
    data = request.get_json(silent=True) or {}
    try:
        contact = submit_contact_message(data)
    except ContactError as err:
        return jsonify({"error": err.message}), err.status_code 
    return jsonify(contact.to_dict()), 201