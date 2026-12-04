# Rewrite the number grid program so that it uses a FOR loop instead of a WHILE loop.

for row in range(3):
    for num in range(1, 4):
        print(num, end=" ")
    print()