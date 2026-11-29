from exceptions.errors import ParameterMissingError, InvalidDataError
import re

def validate_text(value, field: str) -> str:
    if value is None or value == "":
        raise ParameterMissingError(f"{field} value is missing")
    if not isinstance(value, str):
        raise InvalidDataError(f"{field} must be a string")
    if field == "name":
        if not re.match(r"^[A-Za-z\s]+$", value):
            raise InvalidDataError(f"{field}: Invalid value: {value}, only letters and spaces are allowed")
    if field == "email":
        if not re.match(r"^[\w.+-]+@[\w-]+\.[\w.]+$", value):
            raise InvalidDataError(f"Invalid email: {value}")
    if field == "phone":
        if not re.match(r"^\+?\d{10,15}$", value):
            raise InvalidDataError(f"Invalid phone number: {value}")
    return value.strip()

def validate_number(value, field: str, min_value=None, max_value=None) -> float:
    if value is None:
        raise ParameterMissingError(f"{field} is required")
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise InvalidDataError(f"{field} must be a number, got {type(value).__name__}")
    if min_value is not None and value < min_value:
        raise InvalidDataError(f"{field} must be >= {min_value}, got {value}")
    if max_value is not None and value > max_value:
        raise InvalidDataError(f"{field} must be <= {max_value}, got {value}")
    return value