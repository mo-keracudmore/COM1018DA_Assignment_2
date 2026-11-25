# Development

## Setting up your developer environment 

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

All tests are stored in the `tests/` folder at the root of the repository. Files are named for the module they are testing.

To run tests with pytest, ensure you have completed steps in [Setting up your developer environment](#setting-up-your-developer-environment) and then run the command:

```cmd
pytest tests
```

This runs all test files in the tests/ directory. To run a specific test file, add the path to the file, for example:

```cmd
pytest tests/test_roof_slates.py
```

Tests marked with `@pytest.mark.mpl_image_compare` are compared to their baseline images in the `tests/baseline`
directory. The repository’s `pytest.ini` enables `pytest-mpl` image comparisons by default, allowing you to run pytest
tests without needing to add the `--mpl` flag.