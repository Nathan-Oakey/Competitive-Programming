import ipaddress
n, t = map(int, input().split())
p = []
for i in range(n): p.append(input())
for i in range(t):
    g = ipaddress.ip_address(input())
    m = [(j, e) for j, s in enumerate(p) if (e := ipaddress.ip_network(s, strict=False)).version == g.version and g in e]
    print(max(m, key=lambda i: i[1].prefixlen)[0] + 1 if m else -1)