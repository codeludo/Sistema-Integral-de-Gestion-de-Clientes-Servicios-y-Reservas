from exceptions.errors import ParameterMissingError, InvalidDataError
import re

def validate_field(value, field: str) -> str:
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