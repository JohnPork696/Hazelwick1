# Write a program that:
# 1. Asks how many days of readings there are.
# 2. Uses a for loop to ask for the temperature on each day (it may be a decimal, such as 4.5).
# 3. After the loop, outputs the average temperature, the highest temperature and the number of frosty days (days below 0°C).

days = int(input("How many days? "))

total = 0
highest = None
frosty_days = 0

for day in range(1, days + 1):
    print(f"Day {day}")
    temp = float(input("Enter temperature: "))

    total += temp

    if highest is None or temp > highest:
        highest = temp

    if temp < 0:
        frosty_days += 1

if days > 0:
    average = total / days
    print(f"Average temperature: {average:.2f}")
    print(f"Highest temperature: {highest}")
    print(f"Frosty days: {frosty_days}")
else:
    print("No readings were entered.")