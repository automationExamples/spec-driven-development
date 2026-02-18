import pytest
from app.crud import reset_storage


@pytest.fixture(autouse=True)
def clear_storage():
    reset_storage()
