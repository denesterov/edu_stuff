class Vector:
    def __init__(self, x, y):
        self._x = x
        self._y = y

    @property
    def x(self): return self._x

    @property
    def y(self): return self._y

    def __str__(self):
        return f"Vector({self._x}, {self._y})"

    def __add__(self, other):
        return Vector(self._x + other.x, self._y + other.y)

    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, k):
        return Vector(self._x * k, self._y * k)

    def length(self):
        return (self._x ** 2 + self._y ** 2) ** 0.5


a = Vector(1, 2)
b = Vector(3, 4)

print(a)
print(a + b)
print(a * 2)
print(a.length())
print(a.x)
