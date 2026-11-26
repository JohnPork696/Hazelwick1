# Rewrite the number grid program so that it uses a FOR loop instead of a WHILE loop.

v1 = 1

for v1 in range (4):
    v2 = 1
    for v2 in range (4):
        print(v2, end=" ")
    print()