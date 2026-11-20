"""World Data"""

import pycountry
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path


# CONSTANTS
UK_COUNTRY_CODE: str = "GBR" 

# TODO is there a better way of defining decades - think about when new data is available
DECADES: list[tuple[int, int]] = [(1961, 1970), (1971, 1980), (1981, 1990), (1991, 2000), (2001, 2010), (2011, 2020)]

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
OUTPUT_DIR = BASE_DIR / "output_files"

POPULATION_DATA_FILE = DATA_DIR / "World_Population_data_V2.csv"
LIFE_EXPECTANCY_DATA_FILE = DATA_DIR / "World_Life_Expectancy_V2.csv"

LIFE_EXPECTANCY_OUTPUT_FILE = OUTPUT_DIR / "Life_Expectancy.txt"
POPULATION_OUTPUT_FILE = OUTPUT_DIR / "Population.txt"
POPULATION_OUTPUT_PLOT = OUTPUT_DIR / "Population.png"
LIFE_EXPECTANCY_OUTPUT_PLOT = OUTPUT_DIR / "Life_Expectancy.png"

LIFE_EXPECTANCY_SOURCE_URL = "https://data.worldbank.org/indicator/SP.DYN.LE00.IN?locations=1W"
POPULATION_SOURCE_URL = "https://data.worldbank.org/indicator/SP.POP.TOTL?locations=1W"


def validate_country_code() -> str:

    while True:
        # countries 3 letter codes are ISO 3166-1 alpha-3 codes - see https://www.iso.org/iso-3166-country-codes.html
        user_country: str = input("Enter the 3-letter code of the country to compare with the UK, or type 'list countries' to see all options: ").strip().upper()

        # print the list of countries if the user requested it
        if user_country == "LIST COUNTRIES":
            
            # pycountry package can be used to list and validate 3-letter country code - see https://github.com/pycountry/pycountry
            for country in pycountry.countries:
                print(f"{country.alpha_3} - {country.name}")

        elif user_country not in [country.alpha_3 for country in pycountry.countries]:
            print("Invalid country code. Please try again.")
        
        elif user_country == UK_COUNTRY_CODE:
            print("Sorry, you cannot select the UK. Please try again.")
        
        else:
            print(f"Selected country: {user_country}")
            return user_country


def read_file_data(country_code: str, file: str) -> tuple[pd.DataFrame, pd.DataFrame]:
    # skipping the first 4 rows as this data is not part of the table
    file_data: pd.DataFrame = pd.read_csv(file, skiprows=4)

    # get the user country and the uk rows from the data
    country_row: pd.DataFrame = file_data[file_data["Country Code"] == country_code]
    uk_row: pd.DataFrame = file_data[file_data["Country Code"] == UK_COUNTRY_CODE]
    
    return country_row, uk_row


# TODO: missing data logic to be worked on
def calculate_percentage_increase(country_row: pd.DataFrame, uk_row: pd.DataFrame, output_file: str):
    
    # initialise the lists to store the percentage increase values for each decade
    user_country_increase: list = []
    uk_increase: list = []

    # Get row data for user country and UK
    country = country_row.iloc[0]
    uk = uk_row.iloc[0]


    for start_year, end_year in DECADES:
        
        start_col, end_col = str(start_year), str(end_year)

        country_start = country[start_col]
        country_end = country[end_col]
        uk_start = uk[start_col]
        uk_end = uk[end_col]

        # calculate the average for the decade for user country and UK
        country_average = country[start_col:end_col].mean()
        uk_average = uk[start_col:end_col].mean()

        # if the decade average is NaN (all values missing), skip this decade
        # TODO

        # if start or end year for user country is missing, replace with the decade average
        if pd.isna(country_start):
            country_start = country_average
        if pd.isna(country_end):
            country_end = country_average

        # if start or end year for UK is missing, replace with the decade average
        if pd.isna(uk_start):
            uk_start = uk_average
        if pd.isna(uk_end):
            uk_end = uk_average

        # TODO - what to do if a start AND end year are both missing?
        # if I use the average for both values, the percentage increase would be 0%

        # calculate the pecentage increase for each country for the current decade
        country_percentage_increase = ((country_end - country_start) / country_start) * 100
        uk_percentage_increase = ((uk_end - uk_start) / uk_start) * 100

        user_country_increase.append(country_percentage_increase)
        uk_increase.append(uk_percentage_increase)

    with open(output_file, "w") as f:
        f.write(f"Decade\t{country['Country Name']}\tUK\n")
        for i, (start_year, end_year) in enumerate(DECADES):
            f.write(f"{start_year}-{end_year}\t{user_country_increase[i]:.2f}\t{uk_increase[i]:.2f}\n")


def create_plot(file, plot_type, output_plot_file, source_url):
    # initialise the lists to store the decades and percentage increase values
    decades = []
    user_percentage_increase = []
    uk_percentage_increase = []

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
    line1, = ax.plot(decades, user_percentage_increase, label=header[1], linewidth=2.5, marker="o")
    line2, = ax.plot(decades, uk_percentage_increase, label=header[2], linewidth=2.5, marker="o")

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
            wrap=True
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
    user_country = validate_country_code()
    user_row, uk_row = read_file_data(user_country, POPULATION_DATA_FILE)
    calculate_percentage_increase(user_row, uk_row, POPULATION_OUTPUT_FILE)
    create_plot(POPULATION_OUTPUT_FILE, "Population", POPULATION_OUTPUT_PLOT, POPULATION_SOURCE_URL)

    user_row, uk_row = read_file_data(user_country, LIFE_EXPECTANCY_DATA_FILE)
    calculate_percentage_increase(user_row, uk_row, LIFE_EXPECTANCY_OUTPUT_FILE)
    create_plot(LIFE_EXPECTANCY_OUTPUT_FILE, "Life Expectancy", LIFE_EXPECTANCY_OUTPUT_PLOT, LIFE_EXPECTANCY_SOURCE_URL)


if __name__ == "__main__":
    main()
