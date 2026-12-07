class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def set_width(self, width):
        self.width = width

    def set_height(self, height):
        self.height = height

    def get_area(self):
        return self.width * self.height

    def get_perimeter(self):
        return 2 * (self.width + self.height)

    # Pythagoras without needing to import math.sqrt
    def get_diagonal(self):
        return (self.width ** 2 + self.height ** 2) ** 0.5

    def get_picture(self):
        # Bail out early so massive dimensions don't flood the terminal
        if self.width > 50 or self.height > 50:
            return 'Too big for picture.'
        # Build one row of asterisks and multiply it down by height
        return ('*' * self.width + '\n') * self.height

    # Human-readable readout when print() is called on an instance
    def __str__(self):
        return f"Rectangle(width={self.width}, height={self.height})"

    def get_amount_inside(self, shape):
        # Count whole fits along each axis separately (no rotating or liquid area math)
        return (self.width // shape.width) * (self.height // shape.height)


# Inherits all the heavy geometry (area, diagonal, picture, etc.) straight from Rectangle
class Square(Rectangle):
    def __init__(self, side):
        self.width = side
        self.height = side

    # Override parent setters so changing either dimension keeps both sides locked in sync
    def set_width(self, side):
        self.width = side
        self.height = side

    def set_height(self, side):
        self.width = side
        self.height = side

    def set_side(self, side):
        self.height = side
        self.width = side

    def __str__(self):
        return f"Square(side={self.height})"