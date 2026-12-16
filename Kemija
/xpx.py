v = "aeiou"
s = ""
c = input()
l = 0
while (l < len(c)):
    s += c[l]
    if c[l] in v: l += 2
    l += 1
print(s)
