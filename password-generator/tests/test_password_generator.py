
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import pytest
from main import generate_password

def test_password_length():
    password = generate_password(length=16)
    assert len(password) == 16


def test_password_contains_only_selected_characters():
    password = generate_password(
        length=20,
        use_uppercase=False,
        use_lowercase=True,
        use_digits=False,
        use_symbols=False
    )

    assert password.islower()
    assert password.isalpha()


def test_password_with_digits_only():
    password = generate_password(
        length=12,
        use_uppercase=False,
        use_lowercase=False,
        use_digits=True,
        use_symbols=False
    )

    assert password.isdigit()


def test_password_with_no_character_type():
    with pytest.raises(ValueError):
        generate_password(
            length=12,
            use_uppercase=False,
            use_lowercase=False,
            use_digits=False,
            use_symbols=False
        )


def test_password_invalid_length():
    with pytest.raises(ValueError):
        generate_password(length=3)


def test_password_default_options():
    password = generate_password(length=20)

    assert len(password) == 20
    assert any(char.isupper() for char in password)
    assert any(char.islower() for char in password)
    assert any(char.isdigit() for char in password)
