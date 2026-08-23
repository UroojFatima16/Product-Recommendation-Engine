from abc import ABC, abstractmethod
from typing import List, Tuple


class RecommenderBase(ABC):
    """
    Abstract base class for all recommender implementations.

    Any new recommendation strategy (content-based, collaborative,
    hybrid, etc.) must inherit from this and implement `recommend()`.
    This follows the Open/Closed Principle — new algorithms can be
    added without modifying existing code that depends on this interface.
    """

    @abstractmethod
    def fit(self, *args, **kwargs) -> None:
        """Train / build whatever internal structures the recommender needs."""
        raise NotImplementedError

    @abstractmethod
    def recommend(self, item_id: int, top_n: int = 5) -> List[Tuple[int, float]]:
        """
        Return a list of (product_id, score) tuples, sorted by score descending.
        """
        raise NotImplementedError
