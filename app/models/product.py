from datetime import datetime, timezone
from app.extensions import db


class Product(db.Model):
    """Represents a single item for sale, linking out to its Jumia listing."""

    __tablename__ = "products"

    id = db.Column(db.Integer, primary_key=True)
    name = db.Column(db.String(120), nullable=False)
    price = db.Column(db.Numeric(10, 2), nullable=False)
    category = db.Column(db.String(60), nullable=True)
    image_filename = db.Column(db.String(255), nullable=True)
    description = db.Column(db.Text, nullable=True)
    stock_quantity = db.Column(db.Integer, nullable=False, default=0)
    jumia_url = db.Column(db.String(500), nullable=True)
    is_active = db.Column(db.Boolean, nullable=False, default=True)
    created_at = db.Column(
        db.DateTime, nullable=False, default=lambda: datetime.now(timezone.utc)
    )

    def to_dict(self) -> dict:
        return {
            "id": self.id,
            "name": self.name,
            "price": float(self.price),
            "category": self.category,
            "image_url": f"/images/products/{self.image_filename}"
            if self.image_filename
            else None,
            "description": self.description,
            "stock_quantity": self.stock_quantity,
            "jumia_url": self.jumia_url,
        }

    def __repr__(self) -> str:
        return f"<Product {self.id} {self.name}>"