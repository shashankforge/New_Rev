n = int(input("Enter a number: "))
num = n
for i in range(1, n+1):
    if num%3 == 1:
        continue

print(num)