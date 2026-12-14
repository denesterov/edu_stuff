import vector as v
import figures as f


figs = []

r = f.Rectangle(v.Vector(0, 0), v.Vector(3, 4))
figs.append(r)

c = f.Circle(v.Vector(1, 2), 5)
figs.append(c)

t = f.Triangle(v.Vector(0, 0), v.Vector(4, 0), v.Vector(0, 3))
figs.append(t)

figs.append(f.Circle(v.Vector(4, 5), 3))

total_area = 0.0
for f in figs:
    total_area += f.area()
print(f'{total_area=}')


print('AREA: ', sum(f.area() for f in figs))
