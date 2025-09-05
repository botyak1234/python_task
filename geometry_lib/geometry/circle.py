import math
from .shape import Shape

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    
    def area(self):
        if not self.is_valid():
            raise ValueError("Недопустимые параметры круга")
        return math.pi * self.radius ** 2
    
    def is_valid(self):
        return self.radius > 0
    
    @classmethod
    def get_shape_name(cls):
        return "Circle"