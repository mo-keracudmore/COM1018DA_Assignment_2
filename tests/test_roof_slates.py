from unittest.mock import Mock

import pytest

# Following Python best practices, explicitly import only the required functions.
from roof_slates.roof_slates import (
    calculate_slates_required,
    display_slate_requirements,
    get_slate_size,
    validate_user_dimension,
)


def test_validate_user_dimension_valid_input(monkeypatch):
    # Prompt value is not checked (_) therefore I have set it to a dummy string.
    monkeypatch.setattr("builtins.input", lambda _: "10.2")
    assert validate_user_dimension("test prompt") == 10.2


# Use pytest parametrize to allow testing various invalid inputs
@pytest.mark.parametrize(
    ("invalid_input", "expected_message"),
    [
        ("a string", "A numeric value is required."),
        ("10", "Please enter a value with 1 decimal place."),
        ("0.5", "Please enter a value greater than or equal to 1.0."),
    ],
)
def test_validate_user_dimension_invalid_inputs(
    monkeypatch, capsys, invalid_input, expected_message
):
    # The function retries, so providing a valid second input to allow function to return.
    mock_input = Mock(side_effect=[invalid_input, "10.2"])
    monkeypatch.setattr("builtins.input", mock_input)
    result = validate_user_dimension("test prompt")
    assert result == 10.2
    assert expected_message in capsys.readouterr().out
    assert mock_input.call_count == 2


def test_validate_user_dimension_user_quits(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "quit")
    result = validate_user_dimension("test prompt")
    assert result is None


def test_get_slate_size_valid_input(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "1")
    assert get_slate_size() == 1


def test_get_slate_size_invalid_input(monkeypatch, capsys):
    mock_input = Mock(side_effect=["a string", "1"])
    monkeypatch.setattr("builtins.input", mock_input)

    result = get_slate_size()

    assert result == 1
    assert "Invalid slate size. Please enter 1, 2 or 3." in capsys.readouterr().out

    assert mock_input.call_count == 2


def test_get_slate_size_user_quits(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "QUIT")
    result = get_slate_size()
    assert result is None


def test_calculate_slates_required():
    result = calculate_slates_required(5.6, 6.7, 1)
    assert result == (13, 19, {"height_in": 24, "length_in": 12})


def test_display_slate_requirements(capsys):
    display_slate_requirements(5.6, 6.7, 13, 19, {"height_in": 24, "length_in": 12})
    expected_requirements = (
        "\n"
        "Roof length = 5.6 metres.\n"
        "Roof height = 6.7 metres.\n"
        "13 rows x 19 slates.\n"
        "247 24 x 12 inches slates required."
    )
    assert expected_requirements in capsys.readouterr().out
