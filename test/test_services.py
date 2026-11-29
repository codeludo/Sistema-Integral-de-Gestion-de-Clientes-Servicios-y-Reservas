import pytest

from exceptions.errors import InvalidDataError, ParameterMissingError, InconsistentCalculationError
from services.room_service import RoomService
from services.service import Service
from services.equipment_service import EquipmentService
from services.advisory_service import AdvisoryService



# Service

def test_service():
    with pytest.raises(TypeError):
        Service("1", "test", 2.5, 0.1, False) 

# RoomService
def test_valid_services_room():
    service = RoomService("1", "service test", 2.5, 0.1, False, 100, "Sabana de pruebas")
    assert service.id == "1"
    assert service.name == "service test"
    assert service.hourly_rate == 2.5
    assert service.discount == 0.1
    assert service.available == False
    assert service.capacity == 100
    assert service.location == "Sabana de pruebas"

# negative fee
# sale of 150%
# RoomService with 100 attendees and capacity of 99
# RoomService with 99 attendees and capacity of 100
@pytest.mark.parametrize("rate, discount, capacity, error", [
    (-0.6, 0.1, 10, InvalidDataError),
    (0,    0.1, 10, InvalidDataError),
    (23,   1.5, 10, InvalidDataError),
    (23,   None, 10, ParameterMissingError),
    (23,   0.1, 0,  InvalidDataError),
    (23,   0.1, 2.5, InvalidDataError),
])
def test_room_invalid_params(rate, discount, capacity, error):
    with pytest.raises(error):
        RoomService("000", "test", rate, discount, True, capacity, "test")

@pytest.mark.parametrize("hourly_rate, expected_cost", [(0.1, 10.0), (0.09, 9.0)])
def test_service_room_hourly_cost_with_no_tax_and_discount(hourly_rate, expected_cost):
    service = RoomService("000", "test", hourly_rate, 0.0, True, 200, "test")
    calculate_cost_no_tax_no_discount = service.calculate_cost(100)

    assert calculate_cost_no_tax_no_discount == pytest.approx(expected_cost)

@pytest.mark.parametrize("hourly_rate, tax, discount, expected_cost", [(0.1, 0.0, None, 10.0), (0.09, 0.0, None, 9.0), (0.1, 0.0, 0.05, 9.5), (3.0, 0.0, 0.1, 270.0)])
def test_service_room_hourly_cost_with_tax_and_discount(hourly_rate, tax, discount, expected_cost):
    service = RoomService("000", "test", hourly_rate, 0.0, True, 200, "test")
    actual_cost = service.calculate_cost(100, tax=tax, discount=discount)

    assert actual_cost == pytest.approx(expected_cost)

@pytest.mark.parametrize("hours", [-1, "2", 0])
def test_service_cost_no_duration(hours):
    with pytest.raises((InconsistentCalculationError, InvalidDataError)):
        service = RoomService("000", "test", 3, 0.2, True, 200, "test")
        service.calculate_cost(hours)

@pytest.mark.parametrize("tax, discount, expected_cost", [(0.1, 0.0, 1100.0), (0.09, 0.2, 872.0)])
def test_service_room_hourly_cost_with_tax_and_discount(tax, discount, expected_cost):
    service = RoomService("000", "test", 10, discount, True, 200, "test")
    calculate_cost_no_tax_no_discount = service.calculate_cost(100, tax = tax, discount = discount)

    assert calculate_cost_no_tax_no_discount == pytest.approx(expected_cost)

def test_service_room_cost_default_discount():
    service = RoomService("000", "test", 10, 0.2, True, 200, "test")

    assert service.calculate_cost(2) == 16

def test_service_room_cost_tax_invalid():
    service = RoomService("000", "test", 10, 0.2, True, 200, "test")

    with pytest.raises(InconsistentCalculationError):
        service.calculate_cost(2, tax=1.5, discount=service.discount)

def test_service_room_cost_discount_invalid():

    with pytest.raises(InvalidDataError):
        service = RoomService("000", "test", 10, 1.7, True, 200, "test")
        service.calculate_cost(2, tax=0.5, discount=service.discount)

# Equipment Service

def test_equipment_service():
    service = EquipmentService("1", "test equipment", 2.5, 0.1)
    assert service.id == "1"
    assert service.reference == "test equipment"
    assert service.hourly_rate == 2.5
    assert service.discount == 0.1

def test_equipment_service_invalid_params():
    with pytest.raises(InvalidDataError):
        EquipmentService("1", "test equipment", -2.5, 0.1)
    with pytest.raises(InvalidDataError):
        EquipmentService("1", "test equipment", 2.5, 1.5)
    with pytest.raises(ParameterMissingError):
        EquipmentService("1", "test equipment", 2.5, None)

def test_equipment_service_calculate_cost():
    service = EquipmentService("1", "test equipment", 2.5, 0.1)
    assert service.calculate_cost(2, tax=0.05, discount=service.discount) == pytest.approx(4.725)

def test_equipment_service_calculate_cost_invalid_hours():
    service = EquipmentService("1", "test equipment", 2.5, 0.1)
    with pytest.raises(InconsistentCalculationError):
        service.calculate_cost(-1, tax=0.05, discount=service.discount)
    with pytest.raises(InvalidDataError):
        service.calculate_cost("2", tax=0.05, discount=service.discount)
    with pytest.raises(InconsistentCalculationError):
        service.calculate_cost(0, tax=0.05, discount=service.discount)

def test_equipment_service_calculate_cost_invalid_tax():
    service = EquipmentService("1", "test equipment", 2.5, 0.1)
    with pytest.raises(InconsistentCalculationError):
        service.calculate_cost(2, tax=1.5, discount=service.discount)