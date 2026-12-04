# Rewrite the extended number grid program so it uses for loops instead of while loops

row = 1

for row in range(1, 4):
    col = 1
    for col in range(1, 4):
        print(f"({row}, {col})", end=" ")
    print()