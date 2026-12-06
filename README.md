# URL Validator

A Python app that checks whether a given URL has a valid format.

The project uses the third-party `validators` library for URL validation.

## Features

- Accepts a URL from the user through the command line.
- Checks whether the URL is valid.
- Includes unit tests using Pytest.

## Requirements

- Python 3.14.5
- pip

## Installation

1. Clone the repository:

   ```bash
   git clone https://github.com/WontedMachine/url-validator.git
   cd url-validator
   ```

2. Install the project dependencies:

    for users:

    ```bash
     python -m pip install -r requirements.txt
    ```

     for developers:
  
     ```bash
     python -m pip install -r requirements-dev.txt
     ```

## Usage

Run the app from the project root directory:

```bash
python app/main.py
```

Enter a URL when prompted. The app will tell you whether it is valid.

## Running Tests

Run the unit tests using:

```bash
python -m pytest
```

## Linting

Check the code for linting issues:

```bash
python -m ruff check .
```

## Continuous Integration

This project uses GitHub Actions to automatically run a CI pipeline whenever changes are pushed or merged into the `main` branch.

The pipeline runs on a Windows environment and includes:

1. **Restore dependencies:** Installs the required Python packages.
2. **Lint:** Checks the code using Ruff.
3. **Unit tests:** Runs the automated tests using pytest.

