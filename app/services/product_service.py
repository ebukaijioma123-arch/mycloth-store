from app.extensions import db
from app.models import Product


class ProductError(Exception):
    """Raised when a product operation fails for a known reason."""
    def __init__(self, message: str, status_code: int = 400):
        super().__init__(message)
        self.message = message
        self.status_code = status_code


def list_products(category: str | None = None) -> list[Product]:
    """Return all active products, optionally filtered by category."""
    query = Product.query.filter_by(is_active=True)
    if category:
        query = query.filter_by(category=category)
    return query.order_by(Product.created_at.desc()).all()


def get_product(product_id: int) -> Product:
    """Fetch a single active product by ID, or raise ProductError."""
    product = Product.query.filter_by(id=product_id, is_active=True).first()
    if not product:
        raise ProductError("Product not found.", status_code=404)
    return product


def create_product(data: dict) -> Product:
    """Create a new product from validated input data."""
    name = data.get("name")
    price = data.get("price")

    if not name or price is None:
        raise ProductError("Name and price are required.")

    try:
        price = float(price)
    except (TypeError, ValueError):
        raise ProductError("Price must be a valid number.")

    if price < 0:
        raise ProductError("Price cannot be negative.")

    product = Product(
        name=name.strip(),
        price=price,
        category=data.get("category"),
        image_filename=data.get("image_filename"),
        description=data.get("description"),
        stock_quantity=int(data.get("stock_quantity", 0)),
        jumia_url=data.get("jumia_url"),
    )
    db.session.add(product)
    db.session.commit()
    return product


def update_product(product_id: int, data: dict) -> Product:
    """Update an existing product's fields."""
    product = Product.query.get(product_id)
    if "jumia_url" in data:
        product.jumia_url = data["jumia_url"]
    if not product:
        raise ProductError("Product not found.", status_code=404)

    if "name" in data:
        product.name = data["name"].strip()
    if "price" in data:
        try:
            product.price = float(data["price"])
        except (TypeError, ValueError):
            raise ProductError("Price must be a valid number.")
    if "category" in data:
        product.category = data["category"]
    if "image_filename" in data:
        product.image_filename = data["image_filename"]
    if "description" in data:
        product.description = data["description"]
    if "stock_quantity" in data:
        product.stock_quantity = int(data["stock_quantity"])
    if "is_active" in data:
        product.is_active = bool(data["is_active"])

    db.session.commit()
    return product


def delete_product(product_id: int) -> None:
    """Soft-delete a product by marking it inactive (never hard-delete —
    preserves order history that references this product)."""
    product = Product.query.get(product_id)
    if not product:
        raise ProductError("Product not found.", status_code=404)
    product.is_active = False
    db.session.commit()