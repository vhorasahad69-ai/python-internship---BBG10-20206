class Rectangel:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def __eq__(self, other):
        if not
    isinstance(other, Rectangle):
        return
    NotImplemented
        reture self.width * self.heigth == other.width * other.height


r1 = Rectangel(5, 10)
r2 = Rectangle(2, 25)

print("Rectangle 1 Area:", r1.width * r1.height)
print("Rectangle 2 Area:", r2.width * r2.height)

print("Both rectangles are equal:", r1 == r2)