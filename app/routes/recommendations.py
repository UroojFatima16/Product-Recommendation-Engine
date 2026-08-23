from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database import get_db
from app.models.models import Product
from app.ml.content_based import ContentBasedRecommender
from app.services.recommendation_service import RecommendationService
from app.schemas.schemas import RecommendationItem

router = APIRouter(prefix="/recommendations", tags=["Recommendations"])

# NOTE: for a real production app, train once at startup / cache the fitted
# recommender (e.g. in app.state or Redis) instead of refitting per request.
# Keeping it simple here so the flow is easy to follow.


@router.get("/product/{product_id}", response_model=list[RecommendationItem])
def recommend_similar_products(
    product_id: int, top_n: int = 5, db: Session = Depends(get_db)
):
    product = db.query(Product).filter(Product.id == product_id).first()
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    recommender = ContentBasedRecommender()
    service = RecommendationService(db=db, recommender=recommender)

    results = service.get_similar_products(product_id, top_n=top_n)
    return results
