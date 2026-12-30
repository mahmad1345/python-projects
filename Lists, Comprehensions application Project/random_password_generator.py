import random
import string

print("=========== PASSWORD GENERATOR ===========")
# Taking password length
length = int(input("Enter length of password: "))
characters = string.ascii_letters + string.digits +string.punctuation
#Empty password
password = " "
# Generating password
for i in range(length):
    character = random.choice(characters)
    password = password + character

# Display password
print("Your generated password is: ", password)
    