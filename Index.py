num = int(input("Enter any random number: "))

temp = num
digits = 0

if temp == 0:
    digits = 1
else:
    while temp > 0:
        digits += 1
        temp //= 10

temp = num
total = 0

while temp > 0:
    digit = temp % 10
    total += digit ** digits
    temp //= 10

if total == num:
    print(f"Of course, {num} is an Armstrong number.")
else:
    print(f"Of course, {num} isn't an Armstrong number.")