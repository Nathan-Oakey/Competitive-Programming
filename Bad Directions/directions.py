for _ in range(int(input())):
    k, n = input().split()
    o = [str((int(d) + int(k)) % 10) for d in n]
    print("".join(o))
