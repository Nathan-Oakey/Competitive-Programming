import math
for i in range(int(input())):
    s = math.isqrt(len(l := input()))
    g = [l[i * s : (i + 1) * s] for i in range(s)]
    r = reversed(list(zip(*g)))
    print("".join("".join(w) for w in r))
    