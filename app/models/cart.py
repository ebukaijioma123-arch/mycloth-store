import uuid
from datetime import datetime, timezone
from app.extensions import db


class Cart(db.Model):
    """A shopping cart, identified by a token stored in the customer's browser.

    No login required — guests get a cart via a random token saved in
    localStorage/cookie on the frontend. If a user later logs in, this
    can be linked to their account (handled in Milestone 5).
    """

    __tablename__ = "carts"

    id = db.Column(db.Integer, primary_key=True)
    token = db.Column(
        db.String(36), unique=True, nullable=False, default=lambda: str(uuid.uuid4())
    )
    user_id = db.Column(db.Integer, db.ForeignKey("users.id"), nullable=True)
    created_at = db.Column(
        db.DateTime, nullable=False, default=lambda: datetime.now(timezone.utc)
    )

    items = db.relationship(
        "CartItem", backref="cart", cascade="all, delete-orphan", lazy=True
    )

    @property
    def total(self) -> float:
        return sum(item.subtotal for item in self.items)

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "token": self.token,
            "items": [item.to_dict() for item in self.items],
            "total": float(self.total),
        }


class CartItem(db.Model):
    """A single product line inside a cart, with its quantity."""

    __tablename__ = "cart_items"

    id = db.Column(db.Integer, primary_key=True)
    cart_id = db.Column(db.Integer, db.ForeignKey("carts.id"), nullable=False)
    product_id = db.Column(db.Integer, db.ForeignKey("products.id"), nullable=False)
    quantity = db.Column(db.Integer, nullable=False, default=1)

    product = db.relationship("Product", lazy=True)

    @property
    def subtotal(self) -> float:
        return float(self.product.price) * self.quantity

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "product": self.product.to_dict(),
            "quantity": self.quantity,
            "subtotal": self.subtotal,
        }