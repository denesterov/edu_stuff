# 23381

with open('24_23381.txt', 'rt') as f:
    txt = f.read()

L = len(txt)
mx = 0
ms = ''
for i in range(L-3):
    if not txt[i] in '02468':
        continue
    if txt[i + 1] in '0123456789':
        continue
    c = txt[i + 1]
    for j in range(i + 2, L - 2):
        if txt[j] != c:
            break
    if txt[j] in '02468':
        if j - i + 1 > mx:
            mx = j - i + 1
            ms = txt[i:j + 1]

print(ms, mx, len(ms))
