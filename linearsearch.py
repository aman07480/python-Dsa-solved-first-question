arr = [5, 8, 12, 20, 7]
key = 12

found = False
for i in arr:
    if i == key:
        found = True
        break

print("Found" if found else "Not Found")
