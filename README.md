# Currency Converter CLI App
==========================

A simple command-line interface application for converting currencies.

## Features
------------

* Supports conversion between over 160 currencies
* Handles both bidirectional and unidirectional conversions (e.g., USD to EUR)
* Includes a built-in rate data source for accurate conversions
* Fast and efficient, with minimal dependencies

## Installation
---------------

```bash
pip install -r requirements.txt
```

## Usage Examples
-----------------

### Basic Usage

```bash
python app.py convert from=USD to=EUR
```

Converts 100 USD to EUR.

### Supported Commands

* `convert`: Performs a conversion between two currencies.
* `-h` or `--help`: Displays this README and usage information.

## Project Dependencies
-----------------------

* Python 3.8+
* requests (for rate data)
* argparse (for command-line parsing)

Note: This project uses the free exchange rate API from [Xignite](https://www.xignite.com/). Rates are updated every hour.