# EcoBill - COM4005 Computing Principles, Assessment 002
# Estimates an electricity bill from two meter readings and a tariff rate

import math

# Limits from the brief
MIN_READING = 0
MAX_READING = 99999
MIN_TARIFF = 0.05
MAX_TARIFF = 1.00

# Usage categories in kWh (under 150 is low, 150 to 399 is typical, 400 and over is high)
LOW_LIMIT = 150
TYPICAL_LIMIT = 400

READING_RANGE_TEXT = "between 0 and 99,999 kWh"
TARIFF_RANGE_TEXT = "between 0.05 and 1.00 pounds per kWh"
LINE = "=" * 52

# Function to add commas and drop pointless zeros, so 1000.0 shows as 1,000
def format_number(value):
    text = f"{value:,.2f}"
    if text.endswith(".00"):
        return text[:-3]
    if text.endswith("0"):
        return text[:-1]
    return text

# Function to keep asking for a number until a valid one is entered
# must_reach is only used for the current reading so it can't be lower than the previous one
def get_number(prompt, label, low, high, range_text, must_reach=None, reach_message=""):
    while True:
        text = input(prompt).strip()

        # Check it's actually a number
        try:
            value = float(text)
        except ValueError:
            print(f"Error: {label} must be a number. Please try again.")
            continue

        # float() will also accept nan and inf so check for those as well
        if not math.isfinite(value):
            print(f"Error: {label} must be a real number. Please try again.")
            continue

        # Check it's within the allowed range
        if value < low or value > high:
            print(f"Error: {label} must be {range_text}. Please try again.")
            continue

        # Check against the extra minimum if there is one
        if must_reach is not None and value < must_reach:
            print(reach_message)
            continue

        return value

# Function to work out the usage category and advice
def categorise_usage(units_used):
    if units_used < LOW_LIMIT:
        category = "Low Usage"
        advice = "Your electricity use is low. Keep up the good habits."
    elif units_used < TYPICAL_LIMIT:
        category = "Typical Usage"
        advice = "Your electricity use is typical. Switching off devices on standby could help to bring it down."
    else:
        category = "High Usage"
        advice = "Your electricity use is high. Check which appliances use the most power and try to cut back."

    return category, advice

# Function to display the summary
def display_summary(reference, previous, current, units_used, tariff, bill, category, advice):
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

# Main function
def main():
    print("Welcome to EcoBill")

    # Step 1: Get the user reference
    reference = input("Enter your user reference: ").strip()

    # Step 2: Get the previous and current meter readings
    previous = get_number("Enter the previous meter reading (0 to 99,999 kWh): ", "the previous reading",
                          MIN_READING, MAX_READING, READING_RANGE_TEXT)

    # Current reading can't be lower than the previous reading
    lower_message = (f"Error: the current reading cannot be lower than the previous reading "
                     f"({format_number(previous)} kWh). Please try again.")
    current = get_number("Enter the current meter reading (0 to 99,999 kWh): ", "the current reading",
                         MIN_READING, MAX_READING, READING_RANGE_TEXT,
                         must_reach=previous, reach_message=lower_message)

    # Step 3: Get the tariff rate
    tariff = get_number("Enter the tariff rate (0.05 to 1.00 pounds per kWh): ", "the tariff rate",
                        MIN_TARIFF, MAX_TARIFF, TARIFF_RANGE_TEXT)

    # Step 4: Work out the units used and the bill
    # Rounded to 2 decimal places otherwise you get things like 0.0999999999 instead of 0.1
    units_used = round(current - previous, 2)
    estimated_bill = round(units_used * tariff, 2)

    # Step 5: Get the usage category and display the summary
    category, advice = categorise_usage(units_used)
    display_summary(reference, previous, current, units_used, tariff, estimated_bill, category, advice)

if __name__ == "__main__":
    main()
