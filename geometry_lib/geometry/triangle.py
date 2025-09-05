import math
from .shape import Shape

class Triangle(Shape):
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c
    
    def area(self):
        if not self.is_valid():
            raise ValueError("Недопустимые параметры треугольника")
        
        p = (self.a + self.b + self.c) / 2  
        return math.sqrt(p * (p - self.a) * (p - self.b) * (p - self.c))
    
    def is_valid(self):
        if self.a <= 0 or self.b <= 0 or self.c <= 0:
            return False
        
        if (self.a + self.b <= self.c or 
            self.a + self.c <= self.b or 
            self.b + self.c <= self.a):
            return False
            
        return True
    
    def is_right_triangle(self, tolerance=1e-6):
        if not self.is_valid():
            return False
            
        sides = sorted([self.a, self.b, self.c])
        return abs(sides[0]**2 + sides[1]**2 - sides[2]**2) < tolerance
    
    @classmethod
    def get_shape_name(cls):
        return "Triangle"