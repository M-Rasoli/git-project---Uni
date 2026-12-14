
import secrets
import string


def generate_password(
    length=12,
    use_uppercase=True,
    use_lowercase=True,
    use_digits=True,
    use_symbols=True
):
    character_groups = []

    if use_uppercase:
        character_groups.append(string.ascii_uppercase)

    if use_lowercase:
        character_groups.append(string.ascii_lowercase)

    if use_digits:
        character_groups.append(string.digits)

    if use_symbols:
        character_groups.append(string.punctuation)

    if not character_groups:
        raise ValueError("At least one character type must be selected.")

    if length < 4:
        raise ValueError("Password length must be at least 4.")

    if length < len(character_groups):
        raise ValueError(
            "Password length is too short for selected character types."
        )

    all_characters = "".join(character_groups)

    password = [
        secrets.choice(group)
        for group in character_groups
    ]

    password.extend(
        secrets.choice(all_characters)
        for _ in range(length - len(password))
    )

    secrets.SystemRandom().shuffle(password)

    return "".join(password)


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
