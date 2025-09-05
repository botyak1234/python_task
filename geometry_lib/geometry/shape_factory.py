from .circle import Circle
from .triangle import Triangle
from .rectangle import Rectangle

class ShapeFactory:
    
    @staticmethod
    def create_shape(shape_type, *args):
        shape_type = shape_type.lower()
        
        if shape_type == "circle":
            return Circle(*args)
        elif shape_type == "triangle":
            return Triangle(*args)
        elif shape_type == "rectangle":
            return Rectangle(*args)
        else:
            raise ValueError(f"Неизвестный тип фигуры: {shape_type}")
    
    @staticmethod
    def get_available_shapes():
        return ["circle", "triangle", "rectangle"]