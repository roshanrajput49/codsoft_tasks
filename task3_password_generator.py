# CodSoft Task 3: Custom Secure Password Generator
import secrets
import string


def ask_yes_no(question, default=True):
    """Ask a yes/no question and return a Boolean answer."""
    hint = "Y/n" if default else "y/N"
    while True:
        answer = input("{} [{}]: ".format(question, hint)).strip().lower()
        if not answer:
            return default
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("Please answer y or n.")


def generate_password(length, use_lower, use_upper, use_digits, use_symbols):
    """Generate a password containing each selected character type."""
    groups = []
    if use_lower:
        groups.append(string.ascii_lowercase)
    if use_upper:
        groups.append(string.ascii_uppercase)
    if use_digits:
        groups.append(string.digits)
    if use_symbols:
        groups.append("!@#$%^&*()-_=+[]{}?.,")

    if not groups:
        raise ValueError("Select at least one character type.")
    if length < len(groups):
        raise ValueError("Length must be at least {} for the selected types.".format(len(groups)))

    # First choose one character from every selected group, then fill and shuffle.
    password_chars = [secrets.choice(group) for group in groups]
    all_characters = "".join(groups)
    password_chars.extend(secrets.choice(all_characters) for _ in range(length - len(password_chars)))
    secrets.SystemRandom().shuffle(password_chars)
    return "".join(password_chars)


def main():
    print("=== Custom Secure Password Generator ===")
    print("Your password is generated locally and is not saved.\n")

    while True:
        try:
            length = int(input("Password length (4-128): "))
            if 4 <= length <= 128:
                break
            print("Choose a length from 4 to 128.")
        except ValueError:
            print("Enter a whole number.")

    use_lower = ask_yes_no("Include lowercase letters?", True)
    use_upper = ask_yes_no("Include uppercase letters?", True)
    use_digits = ask_yes_no("Include digits?", True)
    use_symbols = ask_yes_no("Include symbols?", True)

    try:
        password = generate_password(length, use_lower, use_upper, use_digits, use_symbols)
    except ValueError as error:
        print("Could not generate password:", error)
        return

    print("\nGenerated password:", password)
    print("Length:", len(password), "characters")
    print("Tip: store it in a trusted password manager and do not reuse it.")


if __name__ == "__main__":
    main()
