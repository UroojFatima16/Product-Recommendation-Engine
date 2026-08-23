from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.models import Purchase, Rating, User, Product
from app.schemas.schemas import (
    PurchaseCreate,
    PurchaseResponse,
    RatingCreate,
    RatingResponse,
)

router = APIRouter(tags=["Interactions"])


def _validate_user_and_product(db: Session, user_id: int, product_id: int):
    if not db.query(User).filter(User.id == user_id).first():
        raise HTTPException(status_code=404, detail="User not found")
    if not db.query(Product).filter(Product.id == product_id).first():
        raise HTTPException(status_code=404, detail="Product not found")


@router.post("/purchases", response_model=PurchaseResponse)
def create_purchase(purchase: PurchaseCreate, db: Session = Depends(get_db)):
    _validate_user_and_product(db, purchase.user_id, purchase.product_id)

    new_purchase = Purchase(**purchase.model_dump())
    db.add(new_purchase)
    db.commit()
    db.refresh(new_purchase)
    return new_purchase


@router.post("/ratings", response_model=RatingResponse)
def create_rating(rating: RatingCreate, db: Session = Depends(get_db)):
    _validate_user_and_product(db, rating.user_id, rating.product_id)

    if not (1 <= rating.rating <= 5):
        raise HTTPException(status_code=400, detail="Rating must be between 1 and 5")

    new_rating = Rating(**rating.model_dump())
    db.add(new_rating)
    db.commit()
    db.refresh(new_rating)
    return new_rating
