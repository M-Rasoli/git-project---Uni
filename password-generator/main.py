
import secrets
import string


def generate_password(
    length=12,
    use_uppercase=True,
    use_lowercase=True,
    use_digits=True,
    use_symbols=True
):
    characters = ""

    if use_uppercase:
        characters += string.ascii_uppercase

    if use_lowercase:
        characters += string.ascii_lowercase

    if use_digits:
        characters += string.digits

    if use_symbols:
        characters += string.punctuation

    if not characters:
        raise ValueError("At least one character type must be selected.")

    if length < 4:
        raise ValueError("Password length must be at least 4.")

    password = "".join(
        secrets.choice(characters)
        for _ in range(length)
    )

    return password


def main():
    print("=" * 35)
    print("       PASSWORD GENERATOR")
    print("=" * 35)

    try:
        length = int(input("Enter password length: "))

        uppercase = input("Include uppercase letters? (y/n): ").lower() == "y"
        lowercase = input("Include lowercase letters? (y/n): ").lower() == "y"
        digits = input("Include numbers? (y/n): ").lower() == "y"
        symbols = input("Include symbols? (y/n): ").lower() == "y"

        password = generate_password(
            length=length,
            use_uppercase=uppercase,
            use_lowercase=lowercase,
            use_digits=digits,
            use_symbols=symbols
        )

        print("\nGenerated Password:")
        print(password)

    except ValueError as error:
        print(f"\nError: {error}")


if __name__ == "__main__":
    main()
