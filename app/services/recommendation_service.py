import pandas as pd
from sqlalchemy.orm import Session

from app.models.models import Product
from app.ml.base_recommender import RecommenderBase


class RecommendationService:
    """
    Service layer that sits between the API routes and the ML layer.

    The recommender is injected via the constructor (Dependency Injection)
    rather than hardcoded — so swapping ContentBasedRecommender for
    CollaborativeRecommender later requires no change here.
    """

    def __init__(self, db: Session, recommender: RecommenderBase):
        self.db = db
        self.recommender = recommender
        self._is_fitted = False

    def train(self):
        """Load products from DB and fit the recommender."""
        products = self.db.query(Product).all()
        df = pd.DataFrame(
            [{"id": p.id, "name": p.name, "description": p.description} for p in products]
        )
        self.recommender.fit(df)
        self._is_fitted = True

    def get_similar_products(self, product_id: int, top_n: int = 5):
        if not self._is_fitted:
            self.train()

        results = self.recommender.recommend(product_id, top_n=top_n)

        enriched = []
        for pid, score in results:
            product = self.db.query(Product).filter(Product.id == pid).first()
            if product:
                enriched.append(
                    {
                        "product_id": product.id,
                        "name": product.name,
                        "price": product.price,
                        "score": round(score, 4),
                    }
                )
        return enriched
