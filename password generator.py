import random
import string

def genarete_password(length):
    letters = string.ascii_letters
    numbers = string.digits
    symbols = string.punctuation

    all_characters = letters + numbers + symbols
    password = ""

    for _ in range(length):
        password += random.choice(all_characters)
    return password

def main():
    print("=== password generator ===")

    while True:
        length_input=input("How long do you want your password to be? ")
        if length_input.isdigit() and int(length_input) > 0:
            length = int(length_input)
            break
        else:
            print("Please enter a valid positive integer for the password length.")

    password = genarete_password(length)
    print(f"Your generated password is: {password}")

if __name__ == "__main__":
    main()
