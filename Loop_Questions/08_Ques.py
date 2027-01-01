n = int(input("Enter any number: "))

count = 0
for i in range(1, n+1):
    if(i%5 == 0):
        count += 1
        
print(f"Numbers between 1 and {n}, divisible by 5 are: {count}")