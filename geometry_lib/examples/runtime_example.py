from geometry import ShapeFactory

def calculate_areas_dynamically():
    shapes_data = [
        {"type": "circle", "params": [5]},
        {"type": "triangle", "params": [3, 4, 5]},
        {"type": "rectangle", "params": [4, 5]},
    ]
    total_area = 0
    for shape_info in shapes_data:
        shape = ShapeFactory.create_shape(shape_info["type"], *shape_info["params"])
        
        area = shape.area()
        total_area += area
        
        print(f"{shape.get_shape_name()}: площадь = {area:.2f}")
    
    print(f"\nОбщая площадь всех фигур: {total_area:.2f}")

if __name__ == "__main__":
    calculate_areas_dynamically()