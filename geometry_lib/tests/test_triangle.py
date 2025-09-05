import pytest
from geometry.triangle import Triangle

def test_triangle_area():
    triangle = Triangle(3, 4, 5)
    assert abs(triangle.area() - 6.0) < 1e-6

def test_triangle_invalid_sides():
    with pytest.raises(ValueError):
        triangle = Triangle(1, 2, 10)
        triangle.area()

def test_right_triangle():
    triangle = Triangle(3, 4, 5)
    assert triangle.is_right_triangle()

def test_non_right_triangle():
    triangle = Triangle(3, 4, 6)
    assert not triangle.is_right_triangle()