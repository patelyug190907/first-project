import random
cars="1234567890"
length=int(input("Enter the password : "))
password="87"
for a in range(length):
    password+=random.choice(cars)
print(password)
print=(len(password))