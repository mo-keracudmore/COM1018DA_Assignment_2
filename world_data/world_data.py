"""World Data"""

from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import pycountry

# CONSTANTS
UK_COUNTRY_CODE: str = "GBR"

DECADES: list[tuple[int, int]] = [
    (1961, 1970),
    (1971, 1980),
    (1981, 1990),
    (1991, 2000),
    (2001, 2010),
    (2011, 2020),
]

BASE_DIR: Path = Path(__file__).resolve().parent
DATA_DIR: Path = BASE_DIR / "data"
OUTPUT_DIR: Path = BASE_DIR / "output_files"

POPULATION_DATA_FILE: Path = DATA_DIR / "World_Population_data_V2.csv"
LIFE_EXPECTANCY_DATA_FILE: Path = DATA_DIR / "World_Life_Expectancy_V2.csv"

LIFE_EXPECTANCY_OUTPUT_FILE: Path = OUTPUT_DIR / "Life_Expectancy.txt"
POPULATION_OUTPUT_FILE: Path = OUTPUT_DIR / "Population.txt"
POPULATION_OUTPUT_PLOT: Path = OUTPUT_DIR / "Population.png"
LIFE_EXPECTANCY_OUTPUT_PLOT: Path = OUTPUT_DIR / "Life_Expectancy.png"

LIFE_EXPECTANCY_SOURCE_URL: str = (
    "https://data.worldbank.org/indicator/SP.DYN.LE00.IN?locations=1W"
)
POPULATION_SOURCE_URL: str = (
    "https://data.worldbank.org/indicator/SP.POP.TOTL?locations=1W"
)


def load_data_file(file: Path) -> pd.DataFrame:
    """Loads a CSV data file into a pandas DataFrame."""
    # TODO add exception handling here - what if the file doesnt exist
    if not file.exists():
        raise FileNotFoundError(f"The file {file} does not exist.")
    # Using skiprows=4 to skip the first 4 rows as this data is not part of the table
    return pd.read_csv(file, skiprows=4)


def validate_country_code(
    population_data: pd.DataFrame, life_expectancy_data: pd.DataFrame
) -> str:
    """
    Validates the user input for a country code, ensures it is not the UK and it exists in the data files with
    available data for years.
    """
    while True:
        user_country: str = (
            input(
                "Enter the 3-letter code of the country to compare with the UK, or type 'list countries' to see all options: "
            )
            .strip()
            .upper()
        )

        # pycountry package used to list and validate 3-letter country code - see https://github.com/pycountry/pycountry
        if user_country == "LIST COUNTRIES":
            for country in pycountry.countries:
                print(f"{country.alpha_3} - {country.name}")

        elif user_country == UK_COUNTRY_CODE:
            print("Sorry, you cannot select the UK. Please try again.")

        elif user_country not in [country.alpha_3 for country in pycountry.countries]:
            print("Invalid country code. Please try again.")
        else:
            population_country = population_data[
                population_data["Country Code"] == user_country
            ]
            life_country = life_expectancy_data[
                life_expectancy_data["Country Code"] == user_country
            ]

            # country not in data files
            if population_country.empty or life_country.empty:
                print("Sorry there is no data for this country. Please try again.")

            # all year values are missing
            # TODO this could be brittle if the data format changes - should I just be checking years in range of DECADES
            # Check if all year values are missing for either country by getting the country row and reading columns 4 or later (which correspond to the years)
            elif (
                population_country.iloc[0, 4:].isna().all()
                or life_country.iloc[0, 4:].isna().all()
            ):
                print("Sorry there is no data for this country. Please try again.")

            else:
                print(f"Selected country: {user_country}")
                return user_country


def get_country_rows(
    country_code: str,
    data_file: pd.DataFrame,
) -> tuple[pd.DataFrame, pd.DataFrame]:
    """returns the rows for the specified country and the UK from the given data file."""
    country_row = data_file[data_file["Country Code"] == country_code]
    uk_row = data_file[data_file["Country Code"] == UK_COUNTRY_CODE]
    return country_row, uk_row


def calculate_percentage_increase(
    country_row: pd.DataFrame, uk_row: pd.DataFrame, output_file: str
):
    """Calculates the percentage increase for each decade for the specified country and the UK, and writes the results to the output file."""
    results: list[tuple[int, int, float, float]] = []

    # Get row data for user country and UK
    country = country_row.iloc[0]
    uk = uk_row.iloc[0]

    for start_year, end_year in DECADES:
        start_col, end_col = str(start_year), str(end_year)

        country_start = country[start_col]
        country_end = country[end_col]
        uk_start = uk[start_col]
        uk_end = uk[end_col]

        # calculate the average for the decade for user country and UK (mean ignores nan values)
        country_average = country[start_col:end_col].mean()
        uk_average = uk[start_col:end_col].mean()

        # if the decade average is NaN (all values missing), skip this decade for both countries to keep comparison aligned
        if pd.isna(country_average) or pd.isna(uk_average):
            continue

        # get the decade values and remove missing values (NaN)
        country_values = country.loc[start_col:end_col].dropna()
        uk_values = uk.loc[start_col:end_col].dropna()

        # START AND END YEAR MISSING
        # if both start & end years are missing, we can't replace with the average as this would return 0% increase
        if pd.isna(country_start) and pd.isna(country_end):
            # if less than 2 values in year, skip the decade
            if len(country_values) < 2:
                continue
            # if there are 2 or more values, use the first and last values as the start and end years for calculation
            country_start = country_values.iloc[0]
            country_end = country_values.iloc[-1]

        if pd.isna(uk_start) and pd.isna(uk_end):
            if len(uk_values) < 2:
                continue
            uk_start = uk_values.iloc[0]
            uk_end = uk_values.iloc[-1]

        # ONLY START OR END YEAR MISSING
        # if start or end year for user country is missing, replace with the decade average
        if pd.isna(country_start):
            country_start = country_average
        if pd.isna(country_end):
            country_end = country_average

        if pd.isna(uk_start):
            uk_start = uk_average
        if pd.isna(uk_end):
            uk_end = uk_average

        # calculate the pecentage increase for each country for the current decade
        country_percentage_increase = (
            (country_end - country_start) / country_start
        ) * 100
        uk_percentage_increase = ((uk_end - uk_start) / uk_start) * 100

        results.append(
            (
                start_year,
                end_year,
                country_percentage_increase,
                uk_percentage_increase,
            )
        )

    # Writes the population increase data to an output file with headers of Decade, Country Name, and UK
    # Decades values are shown to 2 decimal places
    with open(output_file, "w") as f:
        f.write(f"Decade\t{country['Country Name']}\tUK\n")
        for start_year, end_year, country_pct, uk_pct in results:
            f.write(f"{start_year}-{end_year}\t{country_pct:.2f}\t{uk_pct:.2f}\n")


def create_plot(
    file: Path, plot_type: str, output_plot_file: Path, source_url: str
) -> None:
    """Creates plots for the percentage increase data from the given file."""
    # initialise the lists to store the decades and percentage increase values
    decades: list = []
    user_percentage_increase: list = []
    uk_percentage_increase: list = []

    with open(file, "r") as f:
        lines = f.readlines()
        header = lines[0].strip().split("\t")
        for line in lines[1:]:
            parts = line.strip().split("\t")
            decades.append(parts[0])
            user_percentage_increase.append(float(parts[1]))
            uk_percentage_increase.append(float(parts[2]))

    # PLOT LINES
    # layout="constrained" prevents clipping of decade labels.
    fig, ax = plt.subplots(layout="constrained")

    # TODO: if not adding the name  of the country next to the line (see commented out code) these plots don't need to define the variable as its not used
    (line1,) = ax.plot(
        decades, user_percentage_increase, label=header[1], linewidth=2.5, marker="o"
    )
    (line2,) = ax.plot(
        decades, uk_percentage_increase, label=header[2], linewidth=2.5, marker="o"
    )

    # PLOT LABELLING
    # figure titles: https://matplotlib.org/stable/gallery/subplots_axes_and_figures/figure_title.html
    fig.suptitle(
        t=f"{plot_type} Percentage Increase by Decade",
        fontweight="bold",
        fontsize=18,
        verticalalignment="top",
    )
    # source label at bottom left
    fig.supxlabel(
        t=f"Source Data: World Bank. Licensed under CC BY 4.0. {source_url}",
        x=0.05,
        horizontalalignment="left",
        verticalalignment="bottom",
        fontsize=6,
        wrap=True,
    )

    # Axis labels. See: https://matplotlib.org/stable/api/axes_api.html#axis-labels-title-and-legend
    ax.set_xlabel("Decade")
    ax.set_ylabel(f"{plot_type} Percentage Increase")

    # PLOT LINE LEGEND - text overlapping
    # Instead of a legend, I have added the country to the end of the lines
    # Documentation for params: https://matplotlib.org/stable/api/_as_gen/matplotlib.pyplot.text.html
    # User Country
    # ax.text(
    #     x=len(decades) -1,
    #     y=user_percentage_increase[-1],
    #     s=f"  {header[1]}",
    #     color=line1.get_color(),
    #     fontweight="bold",
    #     verticalalignment="center"
    # )

    # # UK
    # ax.text(
    #     x=len(decades) -1,
    #     y=uk_percentage_increase[-1],
    #     s=f"  {header[2]}",
    #     color=line2.get_color(),
    #     fontweight="bold",
    #     verticalalignment="center"
    # )

    # LEGEND
    # Legend outside of the plot area
    # ax.legend(loc="upper left", bbox_to_anchor=(1.02, 1), borderaxespad=0)

    ax.legend()

    # Provides extra space on the right side of the x axis for the text at the end of the lines.
    # ax.set_xlim(-0.5, len(decades) + 1)

    # Don't display the top and right spines
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    # Rotate x-axis labels for better readability.
    ax.set_xticks(range(len(decades)), labels=decades, rotation=45, ha="right")

    fig.savefig(output_plot_file, bbox_inches="tight")
    plt.show()


def main() -> None:
    population_data = load_data_file(POPULATION_DATA_FILE)
    life_expectancy_data = load_data_file(LIFE_EXPECTANCY_DATA_FILE)

    user_country = validate_country_code(population_data, life_expectancy_data)

    user_row, uk_row = get_country_rows(user_country, population_data)
    calculate_percentage_increase(user_row, uk_row, POPULATION_OUTPUT_FILE)
    create_plot(
        POPULATION_OUTPUT_FILE,
        "Population",
        POPULATION_OUTPUT_PLOT,
        POPULATION_SOURCE_URL,
    )

    user_row, uk_row = get_country_rows(user_country, life_expectancy_data)
    calculate_percentage_increase(user_row, uk_row, LIFE_EXPECTANCY_OUTPUT_FILE)
    create_plot(
        LIFE_EXPECTANCY_OUTPUT_FILE,
        "Life Expectancy",
        LIFE_EXPECTANCY_OUTPUT_PLOT,
        LIFE_EXPECTANCY_SOURCE_URL,
    )


if __name__ == "__main__":
    main()
