from app import create_app
from app.extensions import db
from app.models import Product

PRODUCTS = [
    {
        "name": "Premium Cap", "price": 4500, "category": "Caps", "stock_quantity": 10,
        "jumia_url": "https://www.jumia.com.ng/dome-mesh-wig-cap-diy-spandex-mesh-braid-and-wig-hair-cap-unisex-dread-cap-elastic-tick-and-affordable-.-418609201.html",
    },
    {
        "name": "Classic Cap", "price": 3500, "category": "Caps", "stock_quantity": 15,
        "jumia_url": "https://www.jumia.com.ng/fashion-minimalist-black-mens-baseball-cap-adjustable-breathable-outdoor-hat-418556221.html",
    },
    {
        "name": "3 in 1 Condom Boxers", "price": 4500, "category": "Boxers", "stock_quantity": 20,
        "jumia_url": "https://www.jumia.com.ng/dou-color-pure-cotton-3-in-1-mens-flat-angle-underwear-blackbluered-292595815.html",
    },
    {
        "name": "Short Trousers", "price": 4000, "category": "Trousers", "stock_quantity": 8,
        "jumia_url": "https://www.jumia.com.ng/fashion-3pcs-shorts-mens-summer-outdoor-clothing-slim-five-point-trousers-mens-casual-trousers-loose-sportswear-mens-beach-trousers-419077106.html",
    },
    {
        "name": "3 in 1 Banana Boxers", "price": 5000, "category": "Boxers", "stock_quantity": 12,
        "jumia_url": "https://www.jumia.com.ng/fashion-4-pcs-men-boxers-for-man-underwear-boxer-shorts-men-mens-underpants-mens-sexy-underwear-panties-briefs-male-slip-underwears-408800170.html",
    },
    {
        "name": "Armless Top", "price": 5000, "category": "Tops", "stock_quantity": 10,
        "jumia_url": "https://www.jumia.com.ng/mauton-mens-muscular-fit-armless-tshirt-red-breathable-quick-dry-gym-friendly-416791932.html",
    },
    {
        "name": "Football Jersey", "price": 5000, "category": "Jerseys", "stock_quantity": 6,
        "jumia_url": "https://www.jumia.com.ng/veltrixa-wear-mens-oversized-number-28-soccer-jersey-419413378.html",
    },
    {
        "name": "4 in 1 Boys Singlet", "price": 5000, "category": "Singlets", "stock_quantity": 9,
        "jumia_url": "https://www.jumia.com.ng/fashion-3-in-1-singlet-for-men-418472991.html",
    },
    {
        "name": "Hand Glove", "price": 1800, "category": "Accessories", "stock_quantity": 25,
        "jumia_url": "https://www.jumia.com.ng/generic-safety-work-gloves-419165363.html",
    },
    {
        "name": "Condom Cap", "price": 2500, "category": "Caps", "stock_quantity": 14,
        "jumia_url": "https://www.jumia.com.ng/fashion-a-white-stylish-mens-baseball-cap-with-a-distressed-look-featuring-a-vintage-american-design-and-letter-details-inspired-by-korean-fashion.-suitable-for-women-418988275.html",
    },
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