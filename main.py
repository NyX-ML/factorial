n = int(input("Enter a number to find factorial: "))  # Prompt goes inside input()
result = 1  # Start with 1 for multiplication

for i in range(n, 0, -1):  # Multiply from n down to 1
    result *= i

print("Factorial of", n, "is", result)
