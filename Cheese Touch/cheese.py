p, c = map(int, input().split())

s = input()
b = True
for l in s.split("W"):
    if "H" in l and "I" not in l: 
        b = False
        break

    g = l.split("I")
    for i, m in enumerate(g):
        if not m: continue

        if i == 0 or i == len(g) - 1: t = len(m) * p
        else: t = ((len(m) + 1) // 2) * p

        if t >= c: 
            b = False
            break

    if not b: break

print("ALL INFECTED" if b else "CURED")