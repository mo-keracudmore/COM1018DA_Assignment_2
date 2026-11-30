# Roof Slates

## Task Outline

See Task 1: Roofing Slate Calculation in [Assignment Brief](../documentation/COM1018DA-Programming-Assignment-TWO-202627-V3.pdf)

## Flowchart

View the Roof Slates program flowchart: [PDF](../documentation/COM1018DA_Assignment_2_Flowchart.pdf). 

## About the Program

This program estimates how many roof slates are needed based on the roof dimensions and selected slate size.

## Run the Program

First, follow the environment setup instructions in [DEVELOPMENT.md](../DEVELOPMENT.md). From the repository root, run:

```cmd
python roof_slates/roof_slates.py
```

### Inputs

The user enters a roof length and height in metres, at least 1.0 metre, to one decimal place. They will then be prompted to choose a slate size, 1: 24 × 12 in, 2: 18 × 10 in or 3: 16 × 8 in.

The user can enter `quit` at any point during these input requests to exit the program.

### Output

The program will calculate the number of rows, slates per row and total slates required, accommodating a 75mm vertical overlap value between rows to ensure correct slate coverage.