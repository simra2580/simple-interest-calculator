# Simple Interest Calculator

A beginner-friendly Python project that calculates simple interest and the total amount payable from the principal, annual interest rate, and time period.

## Formula

\[
\text{Simple Interest} = \frac{P \times R \times T}{100}
\]

Where:
- **P** = Principal amount
- **R** = Annual interest rate (percentage)
- **T** = Time period (in years)

\[
\text{Total Amount} = P + \text{Simple Interest}
\]

## Features

- Calculates simple interest.
- Calculates the total amount (principal + interest).
- Accepts decimal values for the principal, rate, and time.
- Validates input to prevent negative values and non-numeric entries.
- Includes automated unit tests.

## Requirements

- Python 3.8 or later
- No external packages required

## How to Run

1. Clone or download this repository.
2. Open a terminal in the project directory.
3. Run:

   ```bash
   python calculator.py
   ```

4. Enter the principal amount, annual interest rate, and time in years when prompted.

## Example

For a principal of `1000`, an annual interest rate of `5%`, and a time period of `2` years:

- Simple Interest = `(1000 × 5 × 2) / 100` = `100`
- Total Amount = `1000 + 100` = `1100`

## Run Tests

Run the included unit tests with:

```bash
python -m unittest
```

## Project Structure

```text
simple-interest-calculator/
├── calculator.py
├── test_calculator.py
├── README.md
└── LICENSE
```

## License

This project is licensed under the Apache License 2.0. See [LICENSE](LICENSE) for details.
