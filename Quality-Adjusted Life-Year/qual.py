t = 0
for i in range(int(input())):
    s = list(map(float, input().split()))
    t += (s[0] * s[1])
print(t)