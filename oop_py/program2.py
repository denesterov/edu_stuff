import vector as v
import figures as f


r = f.Rectangle(v.Vector(0, 0), v.Vector(3, 4))
print(r)
print(r.area())

c = f.Circle(v.Vector(1, 2), 5)
print(c)
print(c.area())

t = f.Triangle(v.Vector(0, 0), v.Vector(4, 0), v.Vector(0, 3))
print(t)
print(t.area())
