from abc import ABC, abstractmethod

class Shape(ABC):
    
    @abstractmethod
    def area(self):
        pass
    
    @abstractmethod
    def is_valid(self):
        pass
    
    @classmethod
    @abstractmethod
    def get_shape_name(cls):
        pass