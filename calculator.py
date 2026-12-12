"""Simple Interest Calculator."""


def calculate_simple_interest(principal: float, rate: float, time: float) -> float:
    """Return simple interest for the given principal, annual rate, and time in years."""
    values = (principal, rate, time)
    if any(value < 0 for value in values):
        raise ValueError("Principal, rate, and time must be non-negative.")

    return (principal * rate * time) / 100


def main() -> None:
    print("Simple Interest Calculator")
    try:
        principal = float(input("Enter principal amount: "))
        rate = float(input("Enter annual interest rate (%): "))
        time = float(input("Enter time (years): "))

        interest = calculate_simple_interest(principal, rate, time)
        total = principal + interest

        print(f"Simple Interest: {interest:.2f}")
        print(f"Total Amount: {total:.2f}")
    except ValueError as error:
        print(f"Invalid input: {error}")


if __name__ == "__main__":
    main()
