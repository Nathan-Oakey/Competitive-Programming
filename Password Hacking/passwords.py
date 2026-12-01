print(sum(p * (i + 1) for i, p in enumerate(sorted([float(input().split()[1]) for _ in range(int(input()))], reverse=True))))
