from vector import Vector
import math


class Rectangle:
    def __init__(self, a: Vector, b: Vector):
        self.a = a
        self.b = b

    def area(self):
        w = abs(self.b.x - self.a.x)
        h = abs(self.b.y - self.a.y)
        return w * h

    def __str__(self):
        return f"Rectangle({self.a}, {self.b})"


class Circle:
    def __init__(self, center: Vector, r):
        self.center = center
        self.r = r

    def area(self):
        return math.pi * self.r ** 2

    def __str__(self):
        return f"Circle({self.center}, r={self.r})"


class Triangle:
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def area(self):
        ab = self.b - self.a
        ac = self.c - self.a
        return abs(ab.x * ac.y - ab.y * ac.x) / 2

    def __str__(self):
        return f"Triangle({self.a}, {self.b}, {self.c})"
