import sys
d = list(map(int, sys.stdin.read().split()))
s, n, m = d[:3]
k = d[3:3 + s]
np = 0
nv = 0
w = 2 * n - 1
for i in range(s - w + 1):
    p = i + n - 1
    b = True
    for j in range(i, p):
        if k[j] >= k[j + 1]: 
            b = False
            break
    if b: 
        for j in range(p, i + w - 1):
            if k[j] <= k[j + 1]:
                b = False
                break
    if b: np += 1

w = 2 * m - 1
for i in range(s - w + 1):
    v = i + m - 1
    b = True
    for j in range(i, v):
        if k[j] <= k[j + 1]:
            b = False
            break
    if b: 
        for j in range(v, i + w - 1):
            if k[j] >= k[j + 1]:
                b = False
                break
    if b: nv += 1

print(np, nv)