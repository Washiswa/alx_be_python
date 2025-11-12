# 3. Drawing Patterns with Nested Loops

# Prompt the user for the pattern size
size = int(input("Enter the size of the pattern: "))

# Initialize the row counter
row = 0

# Use a while loop to iterate through rows
while row < size:
    # Use a for loop to print asterisks for each column
    for col in range(size):
        print("*", end="")
    print()
    row += 1  