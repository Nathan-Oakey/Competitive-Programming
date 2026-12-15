d = {}
n, s = map(int, input().split())

for i in range(n):
    t, p = map(int, input().split())
    d[t] = min(d.get(t, float('inf')), p)

c = 0
p = 0
for v in sorted(d.values()):
    if p + v > s:
        break
    p += v
    c += 1

print(c)