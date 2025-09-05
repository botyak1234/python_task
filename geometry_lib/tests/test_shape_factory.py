import pytest
from geometry import ShapeFactory

def test_shape_factory_create_circle():
    circle = ShapeFactory.create_shape("circle", 5)
    assert circle.area() > 0

def test_shape_factory_create_triangle():
    triangle = ShapeFactory.create_shape("triangle", 3, 4, 5)
    assert triangle.area() == 6.0

def test_shape_factory_create_rectangle():
    rectangle = ShapeFactory.create_shape("rectangle", 4, 5)
    assert rectangle.area() == 20

def test_shape_factory_unknown_shape():
    with pytest.raises(ValueError):
        ShapeFactory.create_shape("unknown", 1)

def test_shape_factory_get_available_shapes():
    shapes = ShapeFactory.get_available_shapes()
    assert "circle" in shapes
    assert "triangle" in shapes
    assert "rectangle" in shapes