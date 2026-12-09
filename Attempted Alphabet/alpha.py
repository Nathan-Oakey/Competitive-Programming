l = ["a", "b", "c", "d", "e", "f", "g", "h", "i", "j", "k", "l", "m", "n", "o", "p", "q", "r", "s", "t", "u", "v", "w", "x", "y", "z"]
a = []

for c in input(): 
    if c not in a: a.append(c)
for c in a: l.remove(c)

print("".join(l) if l else "Good Job!")