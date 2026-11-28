import pytest

from exceptions.errors import Error, InvalidDataError

@pytest.fixture
def logger():
    from utils.logger import Logger
    return Logger("TestLogger")

def test_logger_initialization(logger):
    assert logger.get_logger() is not None

def test_logger_exceptions(logger, caplog):
    try:
        raise InvalidDataError("This is a test exception")
    except Error as e:
        logger.exception(f"Captured test exception: {e}")
        assert "Captured test exception: This is a test exception" in caplog.text