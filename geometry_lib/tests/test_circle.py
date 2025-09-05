import pytest
import math
from geometry.circle import Circle

def test_circle_area():
    circle = Circle(5)
    expected_area = math.pi * 25
    assert abs(circle.area() - expected_area) < 1e-6

def test_circle_invalid_radius():
    circle = Circle(-1)
    assert not circle.is_valid()

def test_circle_zero_radius():
    circle = Circle(0)
    assert not circle.is_valid()

def test_circle_area_raises_error():
    with pytest.raises(ValueError):
        circle = Circle(-1)
        circle.area()