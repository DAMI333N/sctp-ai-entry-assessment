# Question 1 - Functions and Conditionals
# Topic: Temperature Converter
#
# Task 1:
# Write a function called convertTemp that accepts two arguments:
# - value: a numeric temperature value
# - unit: a string, either "C" for Celsius or "F" for Fahrenheit
#
# The function should:
# - Convert Celsius to Fahrenheit if unit is "C" → Formula: (value × 9/5) + 32
# - Convert Fahrenheit to Celsius if unit is "F" → Formula: (value − 32) × 5/9
# - Return -1 if unit is neither "C" nor "F"
# - Round the result to 2 decimal places before returning

def convertTemp(value, unit):
    # Check the unit first so an invalid unit short-circuits to -1
    # without attempting arithmetic on a possibly non-numeric value.
    if unit == "C":
        # Celsius -> Fahrenheit
        result = (value * 9/5) + 32
    elif unit == "F":
        # Fahrenheit -> Celsius
        result = (value - 32) * 5/9
    else:
        return -1
    # Round to 2 decimal places as required by the spec
    return round(result, 2)

# Task 2:
# Call the function with the following inputs and print each result:
# convertTemp(100, "C") → Expected: 212.0
# convertTemp(32, "F") → Expected: 0.0
# convertTemp(37, "C") → Expected: 98.6
# convertTemp("invalid","X")→ Expected: -1

# Demonstrate each branch of the function:
print(convertTemp(100, "C"))          # Celsius -> Fahrenheit
print(convertTemp(32, "F"))           # Fahrenheit -> Celsius
print(convertTemp(37, "C"))           # body temperature in F
print(convertTemp("invalid", "X"))    # invalid unit -> -1
