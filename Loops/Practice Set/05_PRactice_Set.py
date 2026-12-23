n = int(input("Enter the number: "))

# i = 0
# for i in range(1, n+1):
#     while(i+n):
#         print(f"The sum of of first {n} natural numbers is {i+n}")
#         i +=1



i = 1
sum = 0
while(i<n+1):
    sum += i
    i+=1

print(sum)
