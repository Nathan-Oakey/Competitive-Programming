d = {}
while ((t := input()) != "0"):
    l = t.split()
    c = 0
    v = []
    for i in range(len(l)):
        if l[i].isdigit():
            if i == 0 or l[i - 1] != "=": c += int(l[i])
        elif l[i] not in "+=":
            if i != len(l) - 1 and l[i + 1] == "=": d[l[i]] = int(l[i + 2])
            elif l[i] in d: c += d[l[i]]
            else: v.append(l[i])
    if "=" in l: continue
    s = ""
    if c != 0 or len(v) == 0:
        s += str(c)
    for i in v:
        s += (" + " + i)
    print(s.lstrip(" +"))
