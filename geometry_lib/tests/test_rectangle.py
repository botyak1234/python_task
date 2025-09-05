import pytest
from geometry.rectangle import Rectangle

def test_rectangle_area():
    rectangle = Rectangle(4, 5)
    assert rectangle.area() == 20

def test_rectangle_invalid_sides():
    rectangle = Rectangle(-1, 5)
    assert not rectangle.is_valid()

def test_rectangle_area_raises_error():
    with pytest.raises(ValueError):
        rectangle = Rectangle(-1, 5)
        rectangle.area()