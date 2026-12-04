import math
n = input()
t = 0

for c in n:
    t += int(c)

n = int(n)
p = True
ap = True

if n % 2 == 0 and n != 2: p = False
if t % 2 == 0 and t != 2: ap = False

if p:
    for i in range(3, math.isqrt(n) + 1, 2):
        if n % i == 0:
            p = False
            break

if p and ap:
    for i in range(3, math.isqrt(t) + 1, 2):
        if t % i == 0:
            ap = False
            break

if p and ap: print("ADDITIVE PRIME")
elif p and not ap: print("PRIME, BUT NOT ADDITIVE")
else: print("COMPOSITE")
    