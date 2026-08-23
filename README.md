# Product Recommendation Engine

FastAPI + PostgreSQL + Scikit-learn REST API with a content-based
product recommendation system.

## Setup

```bash
# 1. Create virtual environment
python -m venv venv
venv\Scripts\activate        # Windows
source venv/bin/activate     # Mac/Linux

# 2. Install dependencies
pip install -r requirements.txt

# 3. Configure database
copy .env.example .env       # Windows
cp .env.example .env         # Mac/Linux
# Edit .env and set DATABASE_URL (or leave blank to use local SQLite)

# 4. Seed sample data (creates tables + inserts demo products)
python seed_data.py

# 5. Run the server
uvicorn app.main:app --reload
```

Visit **http://127.0.0.1:8000/docs** for interactive Swagger UI.

## Try it out

```
GET /recommendations/product/1?top_n=5
```
Returns products similar to product ID 1, based on description similarity.

## Project Structure

```
app/
  database.py            # DB connection/session setup
  main.py                # FastAPI app entrypoint
  models/models.py       # SQLAlchemy ORM models (relational schema)
  schemas/schemas.py      # Pydantic request/response schemas
  ml/
    base_recommender.py   # Abstract base class (RecommenderBase)
    content_based.py      # TF-IDF + cosine similarity implementation
  services/
    recommendation_service.py  # Service layer, connects DB <-> ML
  routes/
    products.py, users.py, interactions.py, recommendations.py
seed_data.py              # Populates DB with demo categories/products
```

## OOP Design Notes

- **Abstraction**: `RecommenderBase` (ABC) defines the contract every
  recommender must follow (`fit()`, `recommend()`).
- **Polymorphism**: Routes/services call `.recommend()` without caring
  which concrete algorithm is behind it.
- **Encapsulation**: `ContentBasedRecommender` hides its TF-IDF matrix
  and index mappings behind public methods.
- **Dependency Injection**: `RecommendationService` receives a
  `RecommenderBase` instance in its constructor — swap in a
  `CollaborativeRecommender` later with zero changes to the service.

## Next Steps (Phase 4 upgrade path)

Add `app/ml/collaborative.py` implementing `RecommenderBase` using a
user-item interaction matrix from `purchases`/`ratings` tables, then
wire it into a new `/recommendations/user/{user_id}` endpoint the
same way `content_based.py` is wired into `/recommendations/product/{id}`.
