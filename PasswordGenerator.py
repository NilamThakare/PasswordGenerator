# Password Generator Program

import random
import string

# User input for password length
length = int(input("Enter the desired length of the password: "))

# Characters to be used for password
characters = string.ascii_letters + string.digits + string.punctuation

# Generate password
password = ""
for i in range(length):
    password += random.choice(characters)

# Display the password
print("Generated Password:", password)
