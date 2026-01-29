# super() function
class shape():
    def __int__(self, color, is_filled):
        self.color = color
        self.is_filled = is_filled

class Circle(shape):
    def __init__(self, color, is_filled, radius):
        super().__init__(color,is_filled)
        self.color = color
        self.is_filled = is_filled
        self.radius = radius


class square(shape):
    def __init__(self, color, is_filled, width):
        super().__init__(color,is_filled)

        self.color = color
        self.is_filled = is_filled
        self.radius = width


class triangle(shape):
    def __init__(self, color, is_filled, width, height):
        super().__init__(color,is_filled)

        self.color = color
        self.is_filled = is_filled
        self.radius = width
        self.height = height


circle = Circle(color = "red", is_filled=True, radius=5 )
circle.color()


