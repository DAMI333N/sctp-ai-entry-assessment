# Question 3 - String Manipulation
# Topic: Name Formatting Utility
#
# Task 1:
# Write a function called formatName(firstName, lastName) that accepts two strings
# and returns a formatted string in this format: "lastName, firstName"
# Example: formatName("John", "Smith") → "Smith, John"

def formatName(firstName, lastName):
    # .capitalize() uppercases the first letter and lowercases the rest,
    # so inputs like "bob" / "BOB" / "bOB" all normalize to "Bob".
    return f"{lastName.capitalize()}, {firstName.capitalize()}"

# Task 2:
# Write a function called formatInitials(firstName, lastName) that returns the
# initials of the person as a string in uppercase.
# Example: formatInitials("john", "smith") → "J.S."
# Note: your function should handle inputs in any case (upper, lower, or mixed)
# and always produce properly capitalised output.

def formatInitials(firstName, lastName):
    # Grab the first character of each name and force uppercase,
    # then join them with periods to get the "X.Y." format.
    return f"{firstName[0].upper()}.{lastName[0].upper()}."

# Task 3:
# Call both functions with the following inputs and print each result:
# formatName("Alice", "Tan") → Expected: "Tan, Alice"
# formatName("bob", "lim") → Expected: "Lim, Bob"
# formatInitials("Alice","Tan") → Expected: "A.T."
# formatInitials("bob","lim") → Expected: "B.L."

# Mix already-capitalised and lowercase inputs to show case normalisation:
print(formatName("Alice", "Tan"))           # already capitalised
print(formatName("bob", "lim"))             # lowercase -> capitalised
print(formatInitials("Alice", "Tan"))       # -> "A.T."
print(formatInitials("bob", "lim"))         # -> "B.L."
