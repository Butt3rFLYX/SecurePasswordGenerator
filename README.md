# Secure Password Generator

[![tests](https://github.com/Butt3rFLYX/SecurePasswordGenerator/actions/workflows/tests.yml/badge.svg)](https://github.com/Butt3rFLYX/SecurePasswordGenerator/actions/workflows/tests.yml)

This project provides a simple Python script that generates secure random passwords. It uses Python's `secrets` module to ensure cryptographically strong randomness.

## Features

* Generate passwords of customizable length
* Every password contains at least one upper case letter, lower case letter, digit, and symbol
* Uses cryptographically secure random functions

## Usage

1. Clone this repository or download the `password_generator.py` script.  
2. Run the script with Python 3:  
   ```
   python password_generator.py
   ```  
3. When prompted, enter the desired password length (4 to 1024). The script will output a randomly generated password. If the input is not valid, it uses the default length of 12.

## Requirements

This script relies only on the Python standard library; no external dependencies are required.

## Running the tests

```
python -m pip install pytest
python -m pytest
```

## Contributing

If you would like to contribute improvements, fork the repository and open a pull request.
