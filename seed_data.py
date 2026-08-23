"""
Run this once after starting fresh to populate the DB with sample
categories and products, so /recommendations endpoint has data to work with.

Usage:
    python seed_data.py
"""

from app.database import SessionLocal, engine, Base
from app.models.models import Category, Product

Base.metadata.create_all(bind=engine)

db = SessionLocal()

categories = [
    Category(name="Electronics"),
    Category(name="Footwear"),
    Category(name="Books"),
]
db.add_all(categories)
db.commit()

electronics = db.query(Category).filter(Category.name == "Electronics").first()
footwear = db.query(Category).filter(Category.name == "Footwear").first()
books = db.query(Category).filter(Category.name == "Books").first()

products = [
    Product(
        name="Wireless Bluetooth Headphones",
        description="Noise cancelling over-ear wireless headphones with long battery life",
        price=59.99,
        category_id=electronics.id,
    ),
    Product(
        name="Bluetooth Earbuds",
        description="Compact wireless earbuds with noise cancellation and charging case",
        price=39.99,
        category_id=electronics.id,
    ),
    Product(
        name="Smartwatch",
        description="Fitness tracking smartwatch with heart rate monitor and GPS",
        price=89.99,
        category_id=electronics.id,
    ),
    Product(
        name="Running Shoes",
        description="Lightweight running shoes with breathable mesh and cushioned sole",
        price=45.00,
        category_id=footwear.id,
    ),
    Product(
        name="Casual Sneakers",
        description="Everyday casual sneakers with breathable mesh design",
        price=35.00,
        category_id=footwear.id,
    ),
    Product(
        name="Hiking Boots",
        description="Durable waterproof hiking boots for rough terrain",
        price=75.00,
        category_id=footwear.id,
    ),
    Product(
        name="Python Programming Book",
        description="Beginner friendly guide to learning Python programming",
        price=25.00,
        category_id=books.id,
    ),
    Product(
        name="Machine Learning Basics",
        description="Introductory book covering machine learning and data science concepts",
        price=30.00,
        category_id=books.id,
    ),
]
db.add_all(products)
db.commit()
db.close()

print("Seed data inserted successfully.")
