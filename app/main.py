from fastapi import FastAPI

from app.database import engine, Base
from app.routes import products, users, interactions, recommendations

# Creates tables if they don't exist yet (fine for dev; use Alembic for real migrations)
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Product Recommendation Engine",
    description="REST API with a content-based ML recommendation system",
    version="1.0.0",
)

app.include_router(products.router)
app.include_router(users.router)
app.include_router(interactions.router)
app.include_router(recommendations.router)


@app.get("/")
def root():
    return {"message": "Recommendation Engine API is running. Visit /docs for Swagger UI."}
