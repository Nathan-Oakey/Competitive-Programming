from collections import Counter
input()
n = list(map(int, input().split()))
c = Counter(n)
d = max((i for i, a in enumerate(n) if c[a] == 1), key=lambda i: n[i], default="none")
print(int(d) + 1 if d != "none" else d)
