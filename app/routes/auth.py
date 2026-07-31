from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token
from app.services.auth_service import register_user, authenticate_user, AuthError

auth_bp = Blueprint("auth", __name__, url_prefix="/api/auth")


@auth_bp.route("/register", methods=["POST"])
def register():
    data = request.get_json(silent=True) or {}
    try:
        user = register_user(
            name=data.get("name"),
            email=data.get("email"),
            password=data.get("password"),
        )
    except AuthError as err:
        return jsonify({"error": err.message}), err.status_code

    access_token = create_access_token(identity=str(user.id))
    return jsonify({"user": user.to_dict(), "access_token": access_token}), 201


@auth_bp.route("/login", methods=["POST"])
def login():
    data = request.get_json(silent=True) or {}
    try:
        user = authenticate_user(
            email=data.get("email"),
            password=data.get("password"),
        )
    except AuthError as err:
        return jsonify({"error": err.message}), err.status_code

    access_token = create_access_token(identity=str(user.id))
    return jsonify({"user": user.to_dict(), "access_token": access_token}), 200