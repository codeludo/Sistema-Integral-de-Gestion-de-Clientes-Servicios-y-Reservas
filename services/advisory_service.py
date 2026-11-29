
from services.service import Service
from utils.logger import Logger
from exceptions.errors import InvalidDataError, ParameterMissingError, InconsistentCalculationError
from utils.validators import validate_text, validate_number

class AdvisoryService(Service):

    logger = Logger("Advisory-Service")

    def __init__(self, id_service: str, specialist: str, specialization: str, discount: float):
        super().__init__(id_service, reference, hourly_rate, discount, )
        self.specialist = specialist
        self.specialization = specialization
        self.logger.info(f"Service advisory created. ID: {id_service}, Specialist: {specialist}")

    @property
    def specialist(self) -> str:
        return self.__specialist

    @specialist.setter
    def specialist(self, value: str):
        value = validate_text(value, "specialist")
        self.__specialist = value

    @property
    def specialization(self) -> str:
        return self.__specialization

    @specialization.setter
    def specialization(self, value: str):
        value = validate_text(value, "specialization")
        self.__specialization = value


    def validate_params(self, hours: float) -> None:
        hours = validate_number(hours, "hours", min_value=1)

    def calculate_cost(self, hours: float, tax: float = 0.0, discount: float | None = None):
        hours = validate_number(hours, "duration")
        if hours <= 0:
            raise InconsistentCalculationError(f"Hours must be > 0, got {hours}")
        if hours > 4:
            return self._apply_tax_and_discount(self.hourly_rate * hours, tax=0.1)
        return self._apply_tax_and_discount(self.hourly_rate * hours)
        
    def describe(self) -> str:
        return f"Advisory Service: ID: {self.id}, Specialist: {self.specialist}, Specialization: {self.specialization}, Hourly Rate: {self.hourly_rate}"

        
