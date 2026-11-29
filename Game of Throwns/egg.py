n, k = map(int, input().split())
c = input().split()
h = [0]
i = 0
while i < len(c):
    if c[i] == "undo":
        m = int(c[i + 1])
        for _ in range(m): h.pop()
        i += 2
    else: 
        p = int(c[i])
        h.append((h[-1] + p) % n)
        i += 1
print(h[-1])