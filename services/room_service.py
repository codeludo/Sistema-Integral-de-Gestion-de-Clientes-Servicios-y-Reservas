
from services.service import Service
from utils.logger import Logger
from exceptions.errors import InvalidDataError, ParameterMissingError, InconsistentCalculationError
from utils.validators import validate_text, validate_number

class RoomService(Service):

    logger = Logger("Room-Service")

    def __init__(self, id_service: str, name: str, hourly_rate: float, discount: float, available: bool, capacity: int, location: str):
        super().__init__(id_service, name, hourly_rate, discount, available)
        self.capacity = capacity
        self.location = location
        self.logger.info(f"Service room created. ID: {id_service}, Location: {location}")
    
    @property
    def capacity(self) -> int:
        return self.__capacity

    @property
    def location(self) -> str:
        return self.__location
    
    @capacity.setter
    def capacity(self, value: int):
        value = validate_number(value, "capacity", min_value=1)
        if not isinstance(value, int):
            raise InvalidDataError(f"capacity must be an integer, got {value}")
        self.__capacity = value

    @location.setter
    def location(self, value: str):
        value = validate_text(value, "location")
        self.__location = value

    def validate_params(self, attendees: int, **kwargs) -> None:
        attendees = validate_number(attendees, "attendees", min_value=1)
        if not isinstance(attendees, int):
            raise InvalidDataError(f"attendees must be an integer, got {attendees}")
        if attendees > self.capacity:
            raise InvalidDataError(f"attendees ({attendees}) exceed capacity ({self.capacity})")

    def calculate_cost(self, hours: float, tax: float = 0.0, discount: float | None = None):
        hours = validate_number(hours, "duration")
        if hours <= 0:
            raise InconsistentCalculationError(f"Hours must be > 0, got {hours}")
        return self._apply_tax_and_discount(self.hourly_rate * hours, tax, discount)
        
    def describe(self) -> str:
        return f"Room Service: ID: {self.id}, Name: {self.name}, Hourly Rate: {self.hourly_rate}, Discount: {self.discount}, Available: {self.available}, Location: {self.location}"

        
