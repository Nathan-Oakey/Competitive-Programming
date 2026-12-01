from collections import deque

g = []
w, h = list(map(int, input().split()))
s = 0
for i in range(h):
    r = input()
    if "*" in r: sr, sc = i, r.index("*")
    g.append(r)

rows, cols = len(g), len(g[0])
d = [[float('inf')] * cols for _ in range(rows)]
d[sr][sc] = 0
dq = deque([(sr, sc)])
f = True

while dq:
    r, c = dq.popleft()
    if g[r][c] == "E":
        print(d[r][c])
        f = False
        break

    for dr, dc in [(-1, 0), (1, 0), (0, -1), (0, 1)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols and g[nr][nc] != "#":
            p = 1 if g[nr][nc] == "D" else 0
            if d[r][c] + p < d[nr][nc]:
                d[nr][nc] = d[r][c] + p
                if p == 0: dq.appendleft((nr, nc))
                else: dq.append((nr, nc))

if f: print("NOT POSSIBLE")