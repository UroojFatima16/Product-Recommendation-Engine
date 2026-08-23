from pydantic import BaseModel
from typing import Optional
from datetime import datetime


# ---------- Category ----------
class CategoryCreate(BaseModel):
    name: str


class CategoryResponse(BaseModel):
    id: int
    name: str

    class Config:
        from_attributes = True


# ---------- Product ----------
class ProductCreate(BaseModel):
    name: str
    description: Optional[str] = None
    price: float
    category_id: int


class ProductResponse(BaseModel):
    id: int
    name: str
    description: Optional[str]
    price: float
    category_id: int

    class Config:
        from_attributes = True


# ---------- User ----------
class UserCreate(BaseModel):
    name: str
    email: str


class UserResponse(BaseModel):
    id: int
    name: str
    email: str
    created_at: datetime

    class Config:
        from_attributes = True


# ---------- Purchase ----------
class PurchaseCreate(BaseModel):
    user_id: int
    product_id: int
    quantity: int = 1


class PurchaseResponse(BaseModel):
    id: int
    user_id: int
    product_id: int
    quantity: int
    purchased_at: datetime

    class Config:
        from_attributes = True


# ---------- Rating ----------
class RatingCreate(BaseModel):
    user_id: int
    product_id: int
    rating: int  # 1-5


class RatingResponse(BaseModel):
    id: int
    user_id: int
    product_id: int
    rating: int
    reviewed_at: datetime

    class Config:
        from_attributes = True


# ---------- Recommendation output ----------
class RecommendationItem(BaseModel):
    product_id: int
    name: str
    price: float
    score: float
