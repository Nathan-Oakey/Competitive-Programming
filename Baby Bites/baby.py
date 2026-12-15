n = int(input())
f = True
for i in range(len((w := input().split()))):
    if w[i] != "mumble": 
        if int(w[i]) != i + 1: 
            f = False
            break
print("makes sense" if f else "something is fishy")
