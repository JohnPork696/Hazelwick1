# Write a program that asks the user which times table they want, then displays that table from 1 to 12.
# Example:
# Which times table? 7
# 1 x 7 = 7
# 2 x 7 = 14
# 3 x 7 = 21
# ...
# 12 x 7 = 84

v1 = int(input("Which times table? "))

for v2 in range (1, 13):
    print(f"{v2} x {v1} = {v2 * v1}")