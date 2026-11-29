from collections import deque
s = input() + input()
g = "123-"
a = [[1, 2], [0, 3], [0, 3], [1, 2]]
q = deque([(s, 0)])
c = {s}
while q:
    t, m = q.popleft()
    if t == g:
        print(m)
        break
    e = t.index("-")
    for n in a[e]:
        b = list(t)
        b[e], b[n] = b[n], b[e]
        ns = "".join(b)
        if ns not in c:
            c.add(ns)
            q.append((ns, m + 1))