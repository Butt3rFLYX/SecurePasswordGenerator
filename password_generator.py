import secrets
import string

DEFAULT_LENGTH = 12
MAX_LENGTH = 1024


def generate_password(length=DEFAULT_LENGTH, use_upper=True, use_lower=True, use_digits=True, use_symbols=True):
    """
    Return a random password of the given length.
    The password contains at least one character of every selected type.
    """
    pools = []
    if use_upper:
        pools.append(string.ascii_uppercase)
    if use_lower:
        pools.append(string.ascii_lowercase)
    if use_digits:
        pools.append(string.digits)
    if use_symbols:
        pools.append(string.punctuation)
    if not pools:
        raise ValueError("No character types selected.")
    if length < len(pools):
        raise ValueError(f"Length must be at least {len(pools)} to include every selected character type.")

    # One character from every selected type, the rest from all of them.
    characters = "".join(pools)
    password = [secrets.choice(pool) for pool in pools]
    password += [secrets.choice(characters) for _ in range(length - len(pools))]
    # Shuffle so the guaranteed characters are not always at the start.
    secrets.SystemRandom().shuffle(password)
    return "".join(password)


def read_length(text):
    """Turn the user's input into a valid length, or return None if it is not valid."""
    try:
        length = int(text)
    except ValueError:
        return None
    if length < 4 or length > MAX_LENGTH:
        return None
    return length


def main():
    try:
        length_input = input("Enter desired password length: ")
    except (KeyboardInterrupt, EOFError):
        print("\nCancelled.")
        return
    length = read_length(length_input)
    if length is None:
        print(f"Invalid length (allowed: 4 to {MAX_LENGTH}); using default length {DEFAULT_LENGTH}.")
        length = DEFAULT_LENGTH
    password = generate_password(length)
    print(f"Generated password: {password}")


if __name__ == "__main__":
    main()
