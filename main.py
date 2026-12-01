"""Educational example of nested conditional checks.

This program is NOT a medical eligibility assessment. Actual donation
eligibility must be determined by qualified blood-bank staff.
"""


def read_non_negative_number(prompt, value_type):
    while True:
        try:
            value = value_type(input(prompt).strip())
            if value < 0:
                print("Please enter a non-negative value.")
                continue
            return value
        except ValueError:
            print("Invalid input. Please enter a valid number.")


def main():
    age = read_non_negative_number("Enter your age in completed years: ", int)

    if age < 18:
        print("You do not meet this example's minimum age criterion.")
        return

    weight = read_non_negative_number("Enter your weight in kg: ", float)

    if weight >= 50:
        print("You meet the age and weight checks in this educational example.")
        print("A blood-bank professional must assess actual donation eligibility.")
    else:
        print("You do not meet this example's minimum weight criterion.")


if __name__ == "__main__":
    main()
