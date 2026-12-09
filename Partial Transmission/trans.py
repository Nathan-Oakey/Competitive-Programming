i = int(input())
b = int(input())
n = list(map(int, input().split()))
for j in range(b, b + i):
    if j not in n: 
        print(j) 
        break