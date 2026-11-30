input()
print(sum(1 for i in list(map(int, input().split())) if int(i) < 0))