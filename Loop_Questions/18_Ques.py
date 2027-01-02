number = 1

while True:
    print(number)
    user_number = int(input("Enter a number: "))

    if user_number % 7 == 0:
        print(f"{user_number} is divisible by 7. Stopping!")
        break

    number += 1