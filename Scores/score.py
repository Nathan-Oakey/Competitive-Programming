s = sorted(list(map(float, input().split())))
if len(s) < 3: print("At least 3 scores needed!")
else: print("Sum of scores (3 lowest removed):", sum(i for i in s[3:]))