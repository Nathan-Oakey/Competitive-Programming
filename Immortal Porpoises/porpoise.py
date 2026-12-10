M = 10**9

def f(n):
    def _f(k):
        if k == 0: return (0, 1)
        a, b = _f(k >> 1)
        c = (a * ((2 * b - a) % M)) % M
        d = (a * a + b * b) % M
        if k & 1: return (d, (c + d) % M)
        return (c, d)
    return _f(n)[0]

for i in range((int(input()))):
    print(i + 1, f(int(input().split()[1])))
