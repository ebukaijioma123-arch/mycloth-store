from flask import Blueprint, request, jsonify
from flask_jwt_extended import jwt_required
from app.services.product_service import (
    list_products,
    get_product,
    create_product,
    update_product,
    delete_product,
    ProductError,
)

products_bp = Blueprint("products", __name__, url_prefix="/api/products")


@products_bp.route("", methods=["GET"])
def get_products():
    """Public: list all active products, optionally filtered by ?category=."""
    category = request.args.get("category")
    products = list_products(category=category)
    return jsonify([p.to_dict() for p in products]), 200


@products_bp.route("/<int:product_id>", methods=["GET"])
def get_single_product(product_id):
    """Public: view a single product's details."""
    try:
        product = get_product(product_id)
    except ProductError as err:
        return jsonify({"error": err.message}), err.status_code
    return jsonify(product.to_dict()), 200


@products_bp.route("", methods=["POST"])
@jwt_required()
def add_product():
    """Protected: create a new product (store owner only)."""
    data = request.get_json(silent=True) or {}
    try:
        product = create_product(data)
    except ProductError as err:
        return jsonify({"error": err.message}), err.status_code
    return jsonify(product.to_dict()), 201


@products_bp.route("/<int:product_id>", methods=["PUT"])
@jwt_required()
def edit_product(product_id):
    """Protected: update an existing product."""
    data = request.get_json(silent=True) or {}
    try:
        product = update_product(product_id, data)
    except ProductError as err:
        return jsonify({"error": err.message}), err.status_code
    return jsonify(product.to_dict()), 200


@products_bp.route("/<int:product_id>", methods=["DELETE"])
@jwt_required()
def remove_product(product_id):
    """Protected: soft-delete a product."""
    try:
        delete_product(product_id)
    except ProductError as err:
        return jsonify({"error": err.message}), err.status_code
    return jsonify({"message": "Product deleted."}), 200