from app import create_app
from app.extensions import db
from app.models import Product

PRODUCTS = [
    {"name": "Premium Cap", "price": 4500, "category": "Caps", "stock_quantity": 10, "jumia_url": "https://www.jumia.com.ng/your-premium-cap-listing"},
    {"name": "Classic Cap", "price": 3500, "category": "Caps", "stock_quantity": 15, "jumia_url": "https://www.jumia.com.ng/your-classic-cap-listing"},
    {"name": "3 in 1 Condom Boxers", "price": 4500, "category": "Boxers", "stock_quantity": 20, "jumia_url": "https://www.jumia.com.ng/your-boxers-listing"},
    {"name": "Short Trousers", "price": 4000, "category": "Trousers", "stock_quantity": 8, "jumia_url": "https://www.jumia.com.ng/your-trousers-listing"},
    {"name": "3 in 1 Banana Boxers", "price": 5000, "category": "Boxers", "stock_quantity": 12, "jumia_url": "https://www.jumia.com.ng/your-banana-boxers-listing"},
    {"name": "Armless Top", "price": 5000, "category": "Tops", "stock_quantity": 10, "jumia_url": "https://www.jumia.com.ng/your-armless-listing"},
    {"name": "Football Jersey", "price": 5000, "category": "Jerseys", "stock_quantity": 6, "jumia_url": "https://www.jumia.com.ng/your-jersey-listing"},
    {"name": "4 in 1 Boys Singlet", "price": 5000, "category": "Singlets", "stock_quantity": 9, "jumia_url": "https://www.jumia.com.ng/your-singlet-listing"},
    {"name": "Hand Glove", "price": 1800, "category": "Accessories", "stock_quantity": 25, "jumia_url": "https://www.jumia.com.ng/your-glove-listing"},
    {"name": "Condom Cap", "price": 2500, "category": "Caps", "stock_quantity": 14, "jumia_url": "https://www.jumia.com.ng/your-condom-cap-listing"},
]


def run_seed():
    app = create_app()
    with app.app_context():
        Product.query.delete()
        db.session.commit()
        for item in PRODUCTS:
            db.session.add(Product(**item))
        db.session.commit()
        print(f"Seeded {len(PRODUCTS)} products.")


if __name__ == "__main__":
    run_seed()