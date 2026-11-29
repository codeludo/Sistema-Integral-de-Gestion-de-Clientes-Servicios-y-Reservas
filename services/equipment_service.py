
from services.service import Service
from utils.logger import Logger
from exceptions.errors import InvalidDataError, ParameterMissingError, InconsistentCalculationError
from utils.validators import validate_text, validate_number

class EquipmentService(Service):

    logger = Logger("Equipment-Service")

    def __init__(self, id_service: str, reference: str, hourly_rate: float, discount: float):
        super().__init__(id_service, reference, hourly_rate, discount, available=True)
        self.reference = reference
        self.logger.info(f"Service equipment created. ID: {id_service}, Reference: {reference}")
    
    @property
    def reference(self) -> str:
        return self.__reference

    
    @reference.setter
    def reference(self, value: str):
        value = validate_text(value, "reference")
        self.__reference = value


    def validate_params(self, hours: float) -> None:
        hours = validate_number(hours, "hours")
        if not isinstance(hours, float):
            raise InvalidDataError(f"hours must be a float, got {hours}")
        if not hours >= 1:
            raise InvalidDataError(f"hours must be >= 1, got {hours}")

    def calculate_cost(self, hours: float, tax: float = 0.05, discount: float | None = None):
        hours = validate_number(hours, "duration")
        if hours <= 0:
            raise InconsistentCalculationError(f"Hours must be > 0, got {hours}")
        return self._apply_tax_and_discount(self.hourly_rate * hours, tax=tax, discount=discount)
        
    def describe(self) -> str:
        return f"Equipment Service: ID: {self.id}, Reference: {self.reference}, Hourly Rate: {self.hourly_rate}, Discount: {self.discount}"

        
