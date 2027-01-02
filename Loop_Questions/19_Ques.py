# pass = int(input("Enter your password here: "))
# password = 12321

# if(pass == password):
#     print("The entered password is correct!")
#     break

# else:
#     print("Enter yor password again!")

password = "secret123"

while True:
    entered_password = input("Enter password: ")
    if entered_password == password:
        print("Access Granted!")
        break
    print("Wrong password. Try Again!")