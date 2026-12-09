"""
EcoBill - a console prototype that estimates a household electricity bill.

COM4005 Computing Principles, Assessment 002.
The program asks for a user reference, two meter readings and a tariff rate,
checks every input, then shows the units used, the estimated bill, a usage
category and a short advice message.
"""

import math

# Limits taken from the assessment brief
MIN_READING = 0
MAX_READING = 99999
MIN_TARIFF = 0.05
MAX_TARIFF = 1.00

# Usage category thresholds in kWh
LOW_LIMIT = 150        # below 150 is Low Usage
TYPICAL_LIMIT = 400    # 150 to 399 is Typical Usage, 400 or more is High Usage

READING_RANGE_TEXT = "between 0 and 99,999 kWh"
TARIFF_RANGE_TEXT = "between 0.05 and 1.00 pounds per kWh"
LINE = "=" * 52


def format_number(value):
    """Show a number with thousands separators and no pointless zeros."""
    text = f"{value:,.2f}"
    if text.endswith(".00"):
        return text[:-3]
    if text.endswith("0"):
        return text[:-1]
    return text


def get_number(prompt, label, low, high, range_text,
               must_reach=None, reach_message=""):
    """Keep asking until the user types a number between low and high.

    must_reach is an optional extra minimum (used for the current reading,
    which cannot be lower than the previous reading).
    """
    while True:
        text = input(prompt).strip()

        # Check 1: is it a number at all?
        try:
            value = float(text)
        except ValueError:
            print(f"Error: {label} must be a number. Please try again.")
            continue

        # float() also accepts 'nan' and 'inf', which are not real readings
        if not math.isfinite(value):
            print(f"Error: {label} must be a real number. Please try again.")
            continue

        # Check 2: is it inside the allowed range?
        if value < low or value > high:
            print(f"Error: {label} must be {range_text}. Please try again.")
            continue

        # Check 3: does it meet the extra minimum, if there is one?
        if must_reach is not None and value < must_reach:
            print(reach_message)
            continue

        return value


def categorise_usage(units_used):
    """Return the usage category and advice message for the units used."""
    if units_used < LOW_LIMIT:
        return "Low Usage", ("Your electricity use is low. "
                             "Keep up the good habits.")
    elif units_used < TYPICAL_LIMIT:
        return "Typical Usage", ("Your electricity use is typical. "
                                 "Switching off devices on standby could "
                                 "help to bring it down.")
    else:
        return "High Usage", ("Your electricity use is high. Check which "
                              "appliances use the most power and try "
                              "to cut back.")


def display_summary(reference, previous, current, units_used, tariff, bill,
                    category, advice):
    """Print the final summary for the user."""
    print()
    print(LINE)
    print("ECOBILL SUMMARY".center(len(LINE)))
    print(LINE)
    print(f"User reference   : {reference}")
    print(f"Previous reading : {format_number(previous)} kWh")
    print(f"Current reading  : {format_number(current)} kWh")
    print(f"Units used       : {format_number(units_used)} kWh")
    print(f"Tariff rate      : £{tariff:.2f} per kWh")
    print(f"Estimated bill   : £{bill:,.2f}")
    print(f"Usage category   : {category}")
    print("-" * len(LINE))
    print(advice)
    print(LINE)


def main():
    print("Welcome to EcoBill")
    reference = input("Enter your user reference: ").strip()

    previous = get_number(
        "Enter the previous meter reading (0 to 99,999 kWh): ",
        "the previous reading", MIN_READING, MAX_READING,
        READING_RANGE_TEXT)

    lower_message = ("Error: the current reading cannot be lower than the "
                     f"previous reading ({format_number(previous)} kWh). "
                     "Please try again.")
    current = get_number(
        "Enter the current meter reading (0 to 99,999 kWh): ",
        "the current reading", MIN_READING, MAX_READING,
        READING_RANGE_TEXT, must_reach=previous,
        reach_message=lower_message)

    tariff = get_number(
        "Enter the tariff rate (0.05 to 1.00 pounds per kWh): ",
        "the tariff rate", MIN_TARIFF, MAX_TARIFF, TARIFF_RANGE_TEXT)

    # Rounding stops floating-point noise such as 0.0999999 showing up
    units_used = round(current - previous, 2)
    estimated_bill = round(units_used * tariff, 2)

    category, advice = categorise_usage(units_used)
    display_summary(reference, previous, current, units_used, tariff,
                    estimated_bill, category, advice)


if __name__ == "__main__":
    main()
    
    