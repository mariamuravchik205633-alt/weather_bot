
from app.shipping import calculate_shipping
import pytest


@pytest.mark.parametrize("weight, zone, expected", [
    (1.0, "local",   120.0),   # 100 + 20*1
    (2.0, "regional", 210.0), # 150 + 30*2
    (3.0, "global",  650.0),  # 500 + 50*3
    (0.0, "local",   100.0),  # минимум 100
])
def test_calculate_shipping_basic(weight, zone, expected):
    assert calculate_shipping(weight, zone) == expected

def test_unknown_zone():
    with pytest.raises(ValueError):
        calculate_shipping(1.0, "moon")
        

def calculate_shipping(weight: float, zone: str) -> float:
    pass

def calculate_shipping(weight: float, zone: str) -> float:
    if weight < 0:
        raise ValueError("Negative weight")
    if zone == "local":
        return 100 + weight * 20
    elif zone == "regional":
        return 150 + weight * 30
    elif zone == "global":
        return 500 + weight * 50
    else:
        raise ValueError("Unknown zone")