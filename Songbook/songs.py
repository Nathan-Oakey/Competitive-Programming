t, n = map(int, input().split())
s = sorted(map(int, input().split()))
a = 0
for i in s: 
    if a + i > t * 60: break
    a += i
print(a)