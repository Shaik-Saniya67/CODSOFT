import random
import string
def generate_password(length, use_upper, use_digits, use_symbols):
    lower = string.ascii_lowercase
    upper = string.ascii_uppercase
    digits = string.digits
    symbols = string.punctuation
    all_chars = lower
    password = []
    if use_upper:
        all_chars += upper
        password.append(random.choice(upper))
    if use_digits:
        all_chars += digits
        password.append(random.choice(digits))
    if use_symbols:
        all_chars += symbols
        password.append(random.choice(symbols))
   
    while len(password) < length:
        password.append(random.choice(all_chars))
    random.shuffle(password)
    return "".join(password)

print("....PASSWORD GENERATOR ....")
try:
    length = int(input("Enter password length (min 4): "))
    if length < 4:
        print("Password length should be at least 4.")
        exit()
except ValueError:
    print("Invalid input. Enter a number.")
    exit()
upper = input("If you want to include uppercase letters? (yes/no): ").lower() == "yes"
digits = input("If you want to include digits? (yes/no): ").lower() == "yes"
symbols = input("Include symbols? (yes/no): ").lower() == "yes"

password = generate_password(length, upper, digits, symbols)

print("Generated Password:", password)
