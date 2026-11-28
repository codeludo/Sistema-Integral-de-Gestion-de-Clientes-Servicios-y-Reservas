import pytest
from exceptions.errors import InvalidDataError, ParameterMissingError

from models.customer import Customer

def test_valid_customer():
    customer = Customer("1", "John Doe", "john.doe@example.com", "+1234567890")
    assert customer.id == "1"
    assert customer.name == "John Doe"
    assert customer.email == "john.doe@example.com"
    assert customer.phone == "+1234567890"

def test_customer_modification_privacy():
    customer = Customer("000", "John Doe", "john@email.com", "4343322223")
    with pytest.raises(InvalidDataError):
        customer.email = "malo"
    assert customer.email == "john@email.com"

@pytest.mark.parametrize("invalid_name", ["John123", 323232121, "  ", "Jo"])
def test_invalid_name(invalid_name):
    with pytest.raises(InvalidDataError):
        Customer("5", invalid_name, "john.doe@example.com", "+1234567890")

@pytest.mark.parametrize("invalid_name", ["", None])
def test_missing_name(invalid_name):
    with pytest.raises(ParameterMissingError):
        Customer("5", invalid_name, "john.doe@example.com", "+1234567890")

@pytest.mark.parametrize("invalid_email", ["invalid-email", 2334444232])
def test_invalid_email(invalid_email):
    with pytest.raises(InvalidDataError):
        Customer("2", "Jane Doe", invalid_email, "+1234567890")

@pytest.mark.parametrize("invalid_email", ["", None ])
def test_missing_email_(invalid_email):
    with pytest.raises(ParameterMissingError):
        Customer("2", "Jane Doe", invalid_email, "+1234567890")

@pytest.mark.parametrize("invalid_phone", ["invalid-phone", 3223233 ])
def test_invalid_phone_(invalid_phone):
    with pytest.raises(InvalidDataError):
        Customer("4", "Alice Smith", "jane.doe@example.com", invalid_phone)

@pytest.mark.parametrize("invalid_phone", ["", None ])
def test_missing_phone(invalid_phone):
    with pytest.raises(ParameterMissingError):
        Customer("4", "Alice Smith", "jane.doe@example.com", invalid_phone)