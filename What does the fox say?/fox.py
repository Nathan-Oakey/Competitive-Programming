for i in range(int(input())):
    s = input().split()
    while ((c := input()) != "what does the fox say?"): s = [i for i in s if i != c.split()[2]]
    print(*s)
