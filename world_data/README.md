# World Data

## Task Outline

See Task 2: Population data analysis in [Assignment Brief](../documentation/COM1018DA-Programming-Assignment-TWO-202627-V3.pdf)

## About the Program

This program compares the percentage increases in population and life expectancy for a selected country and the UK
across six decades, from 1961-1970 to 2011-2020.

Missing endpoint values are handled using the available data for that decade. Decades without enough data for both
countries are omitted from the results and plots.

## Run the Program

Before running the command below, follow the setup instructions in [DEVELOPMENT.md](../DEVELOPMENT.md).

```cmd
python world_data/world_data.py
```

### Input

Enter a three-letter country code for the country to compare with the UK. The program uses the ISO 3166-1 alpha-3
standard (for example `ZWE` for Zimbabwe). See the [official ISO country-code list](https://www.iso.org/iso-3166-country-codes.html).

Type `list countries` to display ISO alpha-3 country codes. The list may include countries that do not have data in the
provided files. The UK cannot be selected. If the code is invalid or the country has no data in the provided files, the
program will prompt you to try again.

The program also reads data from these files in the `data` folder:

* [World_Life_Expectancy_V2.csv](data/World_Life_Expectancy_V2.csv)
* [World_Population_data_V2.csv](data/World_Population_data_V2.csv)

See [Source Data](#source-data) for more information about the datasets.

### Output

The program writes the following files to the `output_files` folder:

* `Population.txt` - population percentage-increase results for the selected country and the UK.
* `Life_Expectancy.txt` - life expectancy percentage-increase results for the selected country and the UK.
* `Population.png` - a plot of the population percentage increases for both countries.
* `Life_Expectancy.png` - a plot of the life expectancy percentage increases for both countries.

## Source Data

The program uses the following World Bank datasets, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/):

- [Population (SP.POP.TOTL)](https://data.worldbank.org/indicator/SP.POP.TOTL?locations=1W)
- [Life expectancy (SP.DYN.LE00.IN)](https://data.worldbank.org/indicator/SP.DYN.LE00.IN?locations=1W)

The plots include the corresponding source URL and license attribution.

## Python Packages Used

* [pycountry](https://pypi.org/project/pycountry/) - lists and validates ISO country codes.
* [pandas](https://pypi.org/project/pandas/) - reads and processes the CSV data.
* [matplotlib](https://pypi.org/project/matplotlib/) - generates the plots.
* [pytest-mpl](https://pytest-mpl.readthedocs.io/en/stable/) - compares test-generated plots with saved baseline images
  to detect visual changes.
