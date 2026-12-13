g = list(map(float, input().split()))
g = g[0] * 0.25 + g[1] * 0.25 + g[2] * 0.5
match g:
    case n if n >= 90: l = "A"
    case n if 80 <= n < 90: l = "B"
    case n if 70 <= n < 80: l = "C"
    case n if 60 <= n < 70: l = "D"
    case n if n < 60: l = "F"
print(l)
