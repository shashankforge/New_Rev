n = int(input("Enter a number: "))
num = 0
original = n

if(n<0):
    print(f"Entered number {n} is not a palindrome")

else:
    while n>0:
        digit = n%10
        num = num * 10 + digit
        n = n// 10
    
    if original == num:
        print(f"Entered number {original} is a palindrome.")
    else:
        print(f"Entered number {original} is not a palindrome.")