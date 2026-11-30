from pathlib import Path
from unittest.mock import Mock

import pytest

# Following Python best practices, explicitly import only the required functions.
from world_data.world_data import (
    calculate_percentage_increase,
    create_plot,
    get_country_rows,
    load_data_file,
    validate_country_code,
)

BASE_DIR = Path(__file__).resolve().parent
INPUT_DATA_DIR = BASE_DIR / "test_data/input"
EXPECTED_OUTPUT_DIR = BASE_DIR / "test_data/output"
TEST_DATA_FILE = INPUT_DATA_DIR / "test_csv_data.csv"
LIST_COUNTRIES_EXPECTED_OUTPUT = EXPECTED_OUTPUT_DIR / "list_countries_output.txt"


# pytest fixture used to load test data from the CSV file, pytest will provide it to tests
# avoids repeated loading in each test function
@pytest.fixture
def load_test_data():
    return load_data_file(TEST_DATA_FILE)


# Note this test doesn't use the pytest fixture for test data as it is directly testing the loader
def test_load_data_file_successful():
    df = load_data_file(TEST_DATA_FILE)
    expected_columns = ["Country Name", "Country Code", "Indicator Name", "Indicator Code"] + [
        str(year) for year in range(1960, 2026)
        ]
    assert all(col in df.columns.tolist() for col in expected_columns), "DataFrame does not match expected columns"


# Note this test doesn't use the pytest fixture for test data as it is directly testing the loader
def test_load_data_file_file_not_found():
    with pytest.raises(FileNotFoundError):
        load_data_file(INPUT_DATA_DIR / "non_existent_file.csv")


def test_validate_country_code_user_lists_countries(monkeypatch, load_test_data, capsys):
    # two inputs provided by user: first to list countries,
    # the second a valid country code to allow the function to complete and return
    mock_input = Mock(side_effect=["list countries", "ZWE"])
    monkeypatch.setattr("builtins.input", mock_input)

    result = validate_country_code(load_test_data, load_test_data)

    # Get the output printed to the console and split it into lines
    output_lines = capsys.readouterr().out.splitlines()

    # Get the expected list of countries from the output file and split into lines
    expected_country_lines = LIST_COUNTRIES_EXPECTED_OUTPUT.read_text(
        encoding="utf-8"
    ).splitlines()

    # check the output matches the expected list of countries followed by the selected country message from the
    # second input
    assert output_lines == expected_country_lines + ["Selected country: ZWE"]
    assert result == "ZWE"


def test_validate_country_code_valid_code_and_country_in_data_file(
    monkeypatch, load_test_data, capsys
):
    mock_input = Mock(return_value="ZWE")
    monkeypatch.setattr("builtins.input", mock_input)

    result = validate_country_code(load_test_data, load_test_data)

    # Get the output printed to the console and split it into lines
    output_lines = capsys.readouterr().out.splitlines()

    # check output matches the expected list of countries followed by the selected country message from the second input
    assert output_lines == ["Selected country: ZWE"]
    assert result == "ZWE"


# Use pytest parametrize to test multiple invalid input scenarios for validate_country_code function, followed by a
# valid input to complete the function
@pytest.mark.parametrize(
    ("first_input", "expected_message"),
    [
        pytest.param(
            "AAA", "Invalid country code. Please try again.", id="invalid-country-code"
        ),
        pytest.param(
            "GBR",
            "Sorry, you cannot select the UK. Please try again.",
            id="uk-selected",
        ),
        pytest.param(
            "USA",
            "Sorry there is no data for this country. Please try again.",
            id="valid-country-but-country-not-in-data-file",
        ),
        pytest.param(
            "ABW",
            "Sorry there is no data for this country. Please try again.",
            id="valid-country-has-no-year-values-in-data-file",
        ),
    ],
)
def test_validate_country_code_after_invalid_input(
    first_input, expected_message, monkeypatch, load_test_data, capsys
):
    """Test different invalid input scenarios for validate_country_code function followed by a valid input."""
    monkeypatch.setattr("builtins.input", Mock(side_effect=[first_input, "ZWE"]))

    result = validate_country_code(load_test_data, load_test_data)
    output_lines = capsys.readouterr().out.splitlines()

    assert output_lines == [expected_message, "Selected country: ZWE"]
    assert result == "ZWE"


def test_get_country_rows(load_test_data):
    country_rows, uk_rows = get_country_rows("ZWE", load_test_data)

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
def test_calculate_percentage_increase(
    load_test_data, tmp_path, country_code, expected_text
):
    country_rows, uk_rows = get_country_rows(country_code, load_test_data)
    output_file = tmp_path / "results.txt"

    calculate_percentage_increase(country_rows, uk_rows, output_file)

    assert output_file.read_text(encoding="utf-8") == expected_text


# Pytest decorator that compares the generated test plot image against a baseline image (stored in tests/baseline)
# See documentation: https://pytest-mpl.readthedocs.io/en/stable/image_mode.html
@pytest.mark.mpl_image_compare
def test_create_plot(tmp_path):
    # Set up input file with content and output file path for use in the test.
    input_file = tmp_path / "country_data.txt"
    input_file.write_text(
        "Decade\tZimbabwe\tUK\n"
        "1961-1970\t32.71\t5.42\n"
        "1971-1980\t31.01\t0.75\n"
        "1981-1990\t35.19\t1.62\n"
        "1991-2000\t14.29\t2.56\n"
        "2001-2010\t11.57\t6.17\n"
        "2011-2020\t14.21\t5.50\n",
        encoding="utf-8"
    )
    output_plot_file = tmp_path / "plot.png"

    fig = create_plot(input_file, "Population", output_plot_file, "http://example-test-url.com")
    ax = fig.axes[0]

    # Checks the x-axis, y-axis, and tick labels.
    assert ax.get_xlabel() == "Decade"
    assert ax.get_ylabel() == "Population Percentage Increase"
    assert [label.get_text() for label in ax.get_xticklabels()] == [
        "1961-1970",
        "1971-1980",
        "1981-1990",
        "1991-2000",
        "2001-2010",
        "2011-2020",
    ]

    # Checks the legend is created with the correct labels.
    legend = ax.get_legend()
    assert legend is not None
    assert [text.get_text() for text in legend.get_texts()] == ["Zimbabwe", "UK"]

    # Checks the title and source text.
    assert [text.get_text() for text in fig.texts] == [
        "Population Percentage Increase by Decade",
        "Source Data: World Bank. Licensed under CC BY 4.0. http://example-test-url.com",
    ]

    # Checks the plots match the input data.
    assert [line.get_ydata().tolist() for line in ax.lines] == [
        [32.71, 31.01, 35.19, 14.29, 11.57, 14.21],
        [5.42, 0.75, 1.62, 2.56, 6.17, 5.50],
    ]

    # Checks that an output file was created with content.
    # figure returned to allow mpl_image_compare to compare against baseline image.
    assert output_plot_file.exists()
    assert output_plot_file.stat().st_size > 0
    return fig
