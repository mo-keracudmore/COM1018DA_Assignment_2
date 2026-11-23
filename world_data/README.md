# World Data

## Task Outline

See Task 2: Population data analysis in [Assignment Brief](../documentation/COM1018DA-Programming-Assignment-TWO-202627-V3.pdf)

## About the Program

This program compares population and life expectancy percentage increases for a selected country and the UK across six decades, from 1960 to 2025.

## Run the Program

First, follow the environment setup instructions in the [root README](../README.md). From the repository root, run:

```cmd
python world_data/world_data.py
```

### Input

The user is asked to enter the 3-letter country code for the country to compare with the UK. Type `list countries` to display available codes. The UK cannot be selected, and invalid codes are rejected - in these cases the user will be prompted again to enter a 3-letter country code.

The program also reads data from the following files from the `data` folder:

* [World_Life_Expectancy_V2.csv](data/World_Life_Expectancy_V2.csv)
* [World_Population_data_V2.csv](data/World_Population_data_V2.csv)

You can view more information on the source data in the following section: [Source Data](#source-data)

### Output

The program outputs the following files to the `output_files` folder:

* Population.txt - contains the population percentage increase data for the user's country and the UK.
* Life_Expectancy.txt - contains the life expectancy percentage increase data for the user's country and the UK.
* Population.png - a plot displaying the population percentage increase data of the user's country and the UK.
* Life_Expectancy.png - a plot displaying the life expectancy percentage increase data of the user's country and the UK.

## Source Data

The program uses the following World Bank datasets, licensed under licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/):

- [Population (SP.POP.TOTL)](https://data.worldbank.org/indicator/SP.POP.TOTL?locations=1W)
- [Life expectancy (SP.DYN.LE00.IN)](https://data.worldbank.org/indicator/SP.DYN.LE00.IN?locations=1W)

The generated plots include the corresponding source URLs and license attribution.

## Python Packages Used

* [pycountry](https://pypi.org/project/pycountry/) - lists and validates country codes.
* [pandas](https://pypi.org/project/pandas/) - reads and processes the CSV data.
* [matplotlib](https://pypi.org/project/matplotlib/) - generates the plots.

        # countries 3 letter codes are ISO 3166-1 alpha-3 codes - see https://www.iso.org/iso-3166-country-codes.html
