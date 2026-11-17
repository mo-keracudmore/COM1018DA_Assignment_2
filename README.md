# COM1018DA: Assignment 2 Digital Assignment - Programming


## Task Documentation

Each task's README includes an overview of the program and instructions for running it.

- [Roof Slates — Task 1](roof_slates/README.md)
- [World Data — Task 2](world_data/README.md)

## Setting up your Developer Environment 

### Virtual Environment - Windows

To set up a virtual environment using Python 3.14 in Windows Command Prompt, run: 

```cmd
py -3.14 -m venv .venv
.venv\Scripts\activate
```

### Virtual Environment - Mac/Linux

To set up a virtual environment using Python 3.14 in a macOS/Linux Bash terminal, run: 

```bash
python3.14 -m venv .venv
source .venv/bin/activate
```

### Install Packages

The packages required to run these programs can be installed using the requirements.txt file:

```cmd
pip install -r requirements.txt
```

### Deactivate Virtual Environment

To deactivate your virtual environment, run `deactivate`.

## Running Tests

Tests are stored in the tests folder at the root of the repository. Files are named for the module they are testing.

To run tests with pytest, ensure you have completed steps in [Setting up your Developer Environment](#setting-up-your-developer-environment) and then run the command:

```cmd
pytest tests
```

This will run all test files within the test folder. To run a specific test file, add the path to the file, for example:

```cmd
pytest tests/test_roof_slates.py
```
