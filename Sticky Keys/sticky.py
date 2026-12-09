s = ""
for c in input(): 
    if not s or c != s[-1]: s += c
print(s)