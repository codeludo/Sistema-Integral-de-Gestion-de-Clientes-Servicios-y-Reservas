from abc import ABC, abstractmethod
from models.base_entity import BaseEntity
from utils.validators import validate_text, validate_number
from exceptions.errors import InvalidDataError, ParameterMissingError, InconsistentCalculationError

class Service(BaseEntity, ABC):
    def __init__(self, id_service: str, name: str, hourly_rate: float, discount: float, available: bool):
        super().__init__(id_service)
        self.name = name
        self.hourly_rate = hourly_rate
        self.discount = discount
        self.available = available

    @property
    def name(self) -> str:
        return self.__name

    @property
    def hourly_rate(self) -> float:
        return self.__hourly_rate

    @property
    def discount(self) -> float:
        return self.__discount

    @property
    def available(self) -> bool:
        return self.__available

    @name.setter
    def name(self, value: str):
        value = validate_text(value, "name")
        self.__name = value

    @hourly_rate.setter
    def hourly_rate(self, value: float):
        value = validate_number(value, "hourly_rate", min_value=0)
        if value <= 0:
            raise InvalidDataError("hourly_rate must be greater than 0")
        self.__hourly_rate = value

    @discount.setter
    def discount(self, value: float):
        value = validate_number(value, "discount", min_value=0, max_value=1)
        self.__discount = value

    @available.setter
    def available(self, value: bool = True):
        if value is None or value == "":
            raise ParameterMissingError("Avaliability is required")
        if not isinstance(value, bool):
            raise InvalidDataError(f"Avaliability must be a boolean, got {type(value).__name__} ")
        self.__available = value

    def _apply_tax_and_discount(self, subtotal: float, tax: float, discount: float | None) -> float:
        if discount is None:
            discount = self.discount
        if not 0 <= tax <= 1:
            raise InconsistentCalculationError(f"tax must be in [0, 1], got {tax}")
        if not 0 <= discount <= 1:
            raise InconsistentCalculationError(f"discount must be in [0, 1], got {discount}")
        total = subtotal * (1 - discount) * (1 + tax)
        if total < 0:
            raise InconsistentCalculationError(f"negative total: {total}")
        return total

    @abstractmethod
    def validate_params(self, **kwargs) -> None: ...

    @abstractmethod
    def calculate_cost(self, hours: float, tax: float = 0.0, discount: float | None = None) -> float: ...