import random
import string

print("===== PASSWORD GENERATOR =====")

length = int(input("Enter password length: "))

if length <= 0:
    print("Please enter a valid password length.")
else:
    characters = string.ascii_letters + string.digits + string.punctuation

    password = ''.join(random.choice(characters) for i in range(length))

    print("Generated Password:", password)