l, a = map(int, input().split())
c = list(map(int, input().split()))
f = True
for i in range(l):
    if c[i] < c[i + 1] and c[i + 1] - c[i] > a: f = False
print("POSSIBLE" if f else "BUG REPORT")
