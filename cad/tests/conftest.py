import pytest

from sundae.build import hardware_parts, printed
from sundae.dims import SIZE


@pytest.fixture(scope="session")
def parts():
    return printed(SIZE) | hardware_parts(SIZE)
