from abc import ABC, abstractmethod

class BaseEntity(ABC):

    def __init__(self, id: str):
        self._id = id

    @property
    def id(self) -> str:
        return self._id

    @abstractmethod
    def describe(self) -> str:
        """Every entity describe itself."""
        pass

    def __str__(self) -> str:
        return self.describe()