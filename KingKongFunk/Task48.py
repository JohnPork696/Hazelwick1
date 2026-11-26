# Write a program that prints a triangle pattern made of asterisks (*). The triangle should have as many rows as the user specifies.
# It should:
#   Ask the user for the height of the triangle (e.g. 5).
#   Use nested for loops to print the pattern.
#   Each row should have one more star than the previous

triangle = int(input("Enter the height of the triangle: "))

for row in range(1, triangle + 1):
    for star in range(row):
        print("*", end="")
    print()