 
import random
import string

# Ask user for password length
length = int(input("Enter password length: "))

# Characters to use in password
letters = string.ascii_letters      # a-z A-Z
digits = string.digits              # 0-9
symbols = string.punctuation        # !@#$%^&* etc

all_chars = letters + digits + symbols

# Generate password
password = ""
for i in range(length):
    password += random.choice(all_chars)

# Display password
print("Generated Password:", password)