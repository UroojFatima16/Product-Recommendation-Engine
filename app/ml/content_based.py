from typing import List, Tuple
import pandas as pd
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

from app.ml.base_recommender import RecommenderBase


class ContentBasedRecommender(RecommenderBase):
    """
    Recommends products similar to a given product based on
    text similarity of their descriptions (TF-IDF + cosine similarity).

    Encapsulation: the similarity matrix and index mappings are
    private implementation details hidden behind fit()/recommend().
    """

    def __init__(self):
        self._products_df: pd.DataFrame | None = None
        self._similarity_matrix = None
        self._id_to_index = {}
        self._index_to_id = {}

    def fit(self, products_df: pd.DataFrame) -> None:
        """
        products_df must have columns: ['id', 'name', 'description'].
        Missing descriptions are treated as empty strings.
        """
        self._products_df = products_df.reset_index(drop=True)
        self._id_to_index = {
            pid: idx for idx, pid in enumerate(self._products_df["id"])
        }
        self._index_to_id = {
            idx: pid for pid, idx in self._id_to_index.items()
        }

        descriptions = self._products_df["description"].fillna("")

        vectorizer = TfidfVectorizer(stop_words="english")
        tfidf_matrix = vectorizer.fit_transform(descriptions)

        self._similarity_matrix = cosine_similarity(tfidf_matrix, tfidf_matrix)

    def recommend(self, item_id: int, top_n: int = 5) -> List[Tuple[int, float]]:
        if self._similarity_matrix is None:
            raise RuntimeError("Recommender not fitted yet. Call fit() first.")

        if item_id not in self._id_to_index:
            return []

        idx = self._id_to_index[item_id]
        scores = list(enumerate(self._similarity_matrix[idx]))

        # exclude the product itself, sort by similarity score descending
        scores = [s for s in scores if s[0] != idx]
        scores.sort(key=lambda x: x[1], reverse=True)

        top_scores = scores[:top_n]
        return [(self._index_to_id[i], float(score)) for i, score in top_scores]
