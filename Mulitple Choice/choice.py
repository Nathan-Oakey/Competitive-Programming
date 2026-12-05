n = int(input())
a = []
d = {}

for i in range(n):
    a.append(input())

s = int(input())
for i in range(s):
    id = int(input())
    g = 0
    for j in range(n):
        if input() == a[j]: g += 1

    d[id] = g

o = input()

if o == "STUDENT_ID_ASC": 
    for i, g in sorted(d.items()): print(f"{i} {g}")
elif o == "STUDENT_ID_DESC":
    for i, g in sorted(d.items(), reverse=True): print(f"{i} {g}")
elif o == "GRADE_ASC":
    for i, g in sorted(d.items(), key= lambda item: (item[1], item[0])): print(f"{i} {g}")
else:
    for i, g in sorted(d.items(), key= lambda item: (-item[1], item[0])): print(f"{i} {g}")