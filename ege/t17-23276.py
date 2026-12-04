# 23276

with open('t17-23276.txt', 'rt') as f:
    data = [int(s) for s in f.readlines()]

m25 = max(i for i in data if abs(i) % 100 == 25)
msum = 0

count = 0
for tri in zip(data, data[1:], data[2:]):
#for i in range(0, len(data) - 2):
#    tri = (data[i], data[i + 1], data[i + 2])
    if sum(1 for i in tri if abs(i) >= 1000 and abs(i) <= 9999) <= 2:
        if sum(tri) <= m25:
            count += 1
            msum = max(msum, sum(tri))
print(count, msum)
