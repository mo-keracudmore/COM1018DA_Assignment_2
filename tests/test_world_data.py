from unittest.mock import Mock
import pytest
# Following python best practices, explicitly import only the required functions.
from world_data.world_data import (
    load_data_file, validate_country_code, get_country_rows, calculate_percentage_increase
    )
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
INPUT_DATA_DIR = BASE_DIR / "test_data/input"
OUTPUT_DATA_DIR = BASE_DIR / "test_data/output"


TEST_DATA = INPUT_DATA_DIR / "test_csv_data.csv"
LIST_COUNTRIES_OUTPUT = OUTPUT_DATA_DIR / "list_countries_output.txt"


# TODO: decide if I should scope this to module as the file is only read and not updated
# pytest fixture used to load test data from the CSV file, pytest will provide it to tests - avoids repeated loading in each test function
@pytest.fixture
def test_data():
    return load_data_file(TEST_DATA)


# Note this test doesn't use the pytest fixture for test data as it is directly testing the loader
def test_load_data_file_successful():
    df = load_data_file(TEST_DATA)
    assert df is not None
    # TODO check contents match


# Note this test doesn't use the pytest fixture for test data as it is directly testing the loader
def test_load_data_file_file_not_found():
    with pytest.raises(FileNotFoundError):
        load_data_file(INPUT_DATA_DIR / "non_existent_file.csv")


def test_validate_country_code_invalid_country_code(monkeypatch, test_data, capsys):
    # two inputs provided by user: first to choose an invalid country code (AAA)
    # the second a valid country to allow the function to complete and return
    mock_input = Mock(side_effect=["AAA", "ZWE"])
    monkeypatch.setattr("builtins.input", mock_input)

    result = validate_country_code(test_data, test_data)

    # Get the output printed to the console and split it into lines
    output_lines = capsys.readouterr().out.splitlines()

    # check the output matches the expected list of countries followed by the selected country message from the second input
    assert output_lines == [
        "Invalid country code. Please try again.",
        "Selected country: ZWE",
    ]
    assert result == "ZWE"


def test_validate_country_code_user_lists_countries(monkeypatch, test_data, capsys):
    # two inputs provided by user: first to list countries,
    # the second a valid country code to allow the function to complete and return
    mock_input = Mock(side_effect=["list countries", "ZWE"])
    monkeypatch.setattr("builtins.input", mock_input)

    result = validate_country_code(test_data, test_data)

    # Get the output printed to the console and split it into lines
    output_lines = capsys.readouterr().out.splitlines()

    # Get the expected list of countries from the output file and split into lines
    expected_country_lines = LIST_COUNTRIES_OUTPUT.read_text(encoding="utf-8").splitlines()

    # check the output matches the expected list of countries followed by the selected country message from the second input
    assert output_lines == expected_country_lines + ["Selected country: ZWE"]
    assert result == "ZWE"


def test_validate_country_code_user_selects_uk(monkeypatch, test_data, capsys):
    # two inputs provided by user: first to choose UK (GBR), second to allow the function to complete and return
    mock_input = Mock(side_effect=["GBR", "ZWE"])
    monkeypatch.setattr("builtins.input", mock_input)

    result = validate_country_code(test_data, test_data)

    # Get the output printed to the console and split it into lines
    output_lines = capsys.readouterr().out.splitlines()

    # check the output matches the expected list of countries followed by the selected country message from the second input
    assert output_lines == [
        "Sorry, you cannot select the UK. Please try again.",
        "Selected country: ZWE",
    ]
    assert result == "ZWE"


def test_validate_country_code_valid_country_code_country_not_in_data_file(monkeypatch, test_data, capsys):
    # two inputs provided by user: first to choose an invalid country code that doesn't exist in data file (USA)
    # the second a valid country to allow the function to complete and return
    mock_input = Mock(side_effect=["USA", "ZWE"])
    monkeypatch.setattr("builtins.input", mock_input)

    result = validate_country_code(test_data, test_data)

    # Get the output printed to the console and split it into lines
    output_lines = capsys.readouterr().out.splitlines()

    # check the output matches the expected list of countries followed by the selected country message from the second input
    assert output_lines == [
        "Sorry there is no data for this country. Please try again.",
        "Selected country: ZWE",
    ]
    assert result == "ZWE"


def test_validate_country_code_valid_country_code_country_data_file_no_years_values(monkeypatch, test_data, capsys):
    # two inputs provided by user: first to choose an country code that doesn't have years values in data file (ABW)
    # the second a valid country to allow the function to complete and return
    mock_input = Mock(side_effect=["ABW", "ZWE"])
    monkeypatch.setattr("builtins.input", mock_input)

    result = validate_country_code(test_data, test_data)

    # Get the output printed to the console and split it into lines
    output_lines = capsys.readouterr().out.splitlines()

    # check the output matches the expected list of countries followed by the selected country message from the second input
    assert output_lines == [
        "Sorry there is no data for this country. Please try again.",
        "Selected country: ZWE",
    ]
    assert result == "ZWE"


def test_validate_country_code_valid_country_code_country_in_data_file(monkeypatch, test_data, capsys):
    mock_input = Mock(return_value="ZWE")
    monkeypatch.setattr("builtins.input", mock_input)

    result = validate_country_code(test_data, test_data)

    # Get the output printed to the console and split it into lines
    output_lines = capsys.readouterr().out.splitlines()

    # check the output matches the expected list of countries followed by the selected country message from the second input
    assert output_lines == ["Selected country: ZWE"]
    assert result == "ZWE"

def test_get_country_rows(test_data):
    country_rows, uk_rows = get_country_rows("ZWE", test_data)

    # check that the returned dataframes contain the correct country codes
    assert country_rows["Country Code"].tolist() == ["ZWE"]
    assert uk_rows["Country Code"].tolist() == ["GBR"]


# Using pytest parametrize to test multiple code branch scenarios and their expected outputs
@pytest.mark.parametrize(
    ("country_code", "expected_text"),
    [
        pytest.param(
            "ZWE",
            "Decade\tZimbabwe\tUK\n"
            "1961-1970\t32.71\t5.42\n"
            "1971-1980\t31.01\t0.75\n"
            "1981-1990\t35.19\t1.62\n"
            "1991-2000\t14.29\t2.56\n"
            "2001-2010\t11.57\t6.17\n"
            "2011-2020\t14.21\t5.50\n",
            id="zimbabwe-all-decade-start-and-end-years-present",

        ),
        pytest.param(
            "AFG",
            "Decade\tAfghanistan\tUK\n"
            "1961-1970\t17.15\t5.42\n"
            "1971-1980\t15.20\t0.75\n"
            "1981-1990\t8.03\t1.62\n"
            "1991-2000\t49.77\t2.56\n"
            "2001-2010\t28.48\t6.17\n"
            "2011-2020\t23.87\t5.50\n",
            id="afghanistan-decade-first-and-last-years-missing",

        ),
        pytest.param(
            "CHN",
            "Decade\tChina\tUK\n"
            "1961-1970\t10.91\t5.42\n"
            "1971-1980\t5.87\t0.75\n"
            "1981-1990\t10.91\t1.62\n"
            "1991-2000\t9.72\t2.56\n"
            "2001-2010\t2.11\t6.17\n"
            "2011-2020\t1.80\t5.50\n",
            id="china-decade-all-start-years-missing",
        ),
        pytest.param(
            "FRA",
            "Decade\tFrance\tUK\n"
            "1961-1970\t3.94\t5.42\n"
            "1971-1980\t2.65\t0.75\n"
            "1981-1990\t1.98\t1.62\n"
            "1991-2000\t1.67\t2.56\n"
            "2001-2010\t2.85\t6.17\n"
            "2011-2020\t1.70\t5.50\n",
            id="france-decade-all-end-years-missing",
        ),
        pytest.param(
            "JPN",
            "Decade\tJapan\tUK\n"
            "1961-1970\t9.94\t5.42\n"
            "1971-1980\t10.51\t0.75\n"
            "1981-1990\t4.94\t1.62\n"
            "1991-2000\t2.32\t2.56\n"
            "2001-2010\t0.72\t6.17\n"
            "2011-2020\t-1.23\t5.50\n",
            id="japan-one-decade-missing",
        ),
    ],
)
def test_calculate_percentage_increase(test_data, tmp_path, country_code, expected_text):
    country_rows, uk_rows = get_country_rows(country_code, test_data)
    output_file = tmp_path / "results.txt"

    calculate_percentage_increase(country_rows, uk_rows, str(output_file))

    assert output_file.read_text(encoding="utf-8") == expected_text