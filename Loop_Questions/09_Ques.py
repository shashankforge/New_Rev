'''
6! = 6 x 5 x 4 x 3 x 2 x 1 = 720
5! = 5 x 4 x 3 x 2 x 1 = 120
4! = 4 x 3 x 2 x 1 = 24
3! = 3 x 2 x 1 = 6
2! = 2 x 1 = 2
'''

n = int(input("Enter a number: "))

fact = 1
if(n>0):
    for i in range(1, n+1):
        fact *= i
    print(fact)