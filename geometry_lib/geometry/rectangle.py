from .shape import Shape

class Rectangle(Shape):
    def __init__(self, width, height):
        self.width = width
        self.height = height
    
    def area(self):
        if not self.is_valid():
            raise ValueError("Недопустимые параметры прямоугольника")
        return self.width * self.height
    
    def is_valid(self):
        return self.width > 0 and self.height > 0
    
    @classmethod
    def get_shape_name(cls):
        return "Rectangle"