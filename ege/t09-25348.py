d = [[int(s) for s in ln.split()] for ln in open('t09-25348.txt').readlines()]
cnt = 0
for r in d:
    n3 = [i for i in r if r.count(i) == 3]
    n1 = [i for i in r if r.count(i) == 1]
    if len(n3) == 3 and len(n1) == 4 and max(r) in n1:
       cnt += 1
print(cnt) 
