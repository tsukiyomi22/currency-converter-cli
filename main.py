"""
Currency Converter CLI App

This script provides a simple command-line interface for converting between currencies.
It uses the current exchange rates from the European Central Bank's website.

Usage:
    python main.py -h | --help for help messages
    python main.py convert <amount> <from_currency> <to_currency>

Available Currencies:
    - EUR (Euro)
    - USD (US Dollar)
    - GBP (British Pound)
    - JPY (Japanese Yen)

"""

import argparse
import requests

def get_exchange_rate(from_currency: str, to_currency: str) -> float:
    """
    Get the current exchange rate from the European Central Bank's website.

    Args:
        from_currency (str): The currency to convert from.
        to_currency (str): The currency to convert to.

    Returns:
        float: The conversion factor.
    """
    url = f"https://www.ecb.europa.eu/stats/eurofxref/eurfxref-daily.xml"
    response = requests.get(url)
    if response.status_code != 200:
        raise ValueError(f"Failed to retrieve exchange rates. Status code: {response.status_code}")
    root = response.content.decode().splitlines()[1]
    for line in root.split("<"):
        if from_currency.upper() == line.split(">")[0].strip():
            return float(line.split("<")[1].split(" ")[0])
        elif to_currency.upper() == line.split(">")[0].strip():
            return float(line.split("<")[1].split(" ")[0])

def convert_amount(amount: float, from_currency: str, to_currency: str) -> float:
    """
    Convert an amount of money from one currency to another.

    Args:
        amount (float): The amount of money.
        from_currency (str): The currency to convert from.
        to_currency (str): The currency to convert to.

    Returns:
        float: The converted amount.
    """
    conversion_factor = get_exchange_rate(from_currency, to_currency)
    return amount * conversion_factor

def main() -> None:
    parser = argparse.ArgumentParser(description="Currency Converter CLI App")
    parser.add_argument("amount", type=float, help="The amount of money to convert.")
    parser.add_argument("-f", "--from-currency", type=str, default="EUR", help="The currency to convert from (default: EUR).")
    parser.add_argument("-t", "--to-currency", type=str, default="USD", help="The currency to convert to (default: USD).")
    args = parser.parse_args()

    try:
        converted_amount = convert_amount(args.amount, args.from_currency, args.to_currency)
        print(f"{args.amount} {args.from_currency} is equal to {converted_amount:.2f} {args.to_currency}")
    except ValueError as e:
        print(str(e))

if __name__ == "__main__":
    main()