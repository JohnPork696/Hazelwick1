# Rewrite Task35.py to use a post-condition loop

total = 0
while True:
    num = int(input("Enter a whole number: "))
    total = num + total
    if total <= 100:
        print(f"You need {100 - total} more.")
    else:
        print("Total is 100 or more.")
        break