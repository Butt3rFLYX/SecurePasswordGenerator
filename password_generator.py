import secrets
import string


def generate_password(length=12, use_upper=True, use_lower=True, use_digits=True, use_symbols=True):
    characters = ""
    if use_upper:
        characters += string.ascii_uppercase
    if use_lower:
        characters += string.ascii_lowercase
    if use_digits:
        characters += string.digits
    if use_symbols:
        characters += string.punctuation
    if not characters:
        raise ValueError("No character types selected.")
    return "".join(secrets.choice(characters) for _ in range(length))


def main():
    try:
        length_input = input("Enter desired password length: ")
        length = int(length_input)
    except ValueError:
        print("Invalid input; using default length 12.")
        length = 12
    password = generate_password(length)
    print(f"Generated password: {password}")


if __name__ == "__main__":
    main()
