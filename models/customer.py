import re
from utils.validators import validate_field
from models.base_entity import BaseEntity
from exceptions.errors import InvalidDataError
from utils.logger import Logger


class Customer(BaseEntity):

    logger = Logger("Customer")

    def __init__(self, id_customer: str, name: str, email: str, phone: str):
        super().__init__(id_customer)
        self.name = name
        self.email = email
        self.phone = phone
        self.logger.info("Customer created")

    @property
    def name(self) -> str:
        return self.__name
    
    @property
    def email(self) -> str:
        return self.__email

    @property
    def phone(self) -> str:
        return self.__phone

    @name.setter
    def name(self, value: str):
        value = validate_field(value, "name")
        if not len(value) >= 3:
            raise InvalidDataError(f"Name must be at least 3 characters long: {value!r}")
        self.__name = value

    @email.setter
    def email(self, value: str):
        value = validate_field(value, "email")
        self.__email = value

    @phone.setter
    def phone(self, value: str):
        value = validate_field(value, "phone")
        self.__phone = value

    def describe(self) -> str:
        return f"Client ID: {self.id}, Name: {self.name}, Email: {self.email}, Phone: {self.phone}"
    