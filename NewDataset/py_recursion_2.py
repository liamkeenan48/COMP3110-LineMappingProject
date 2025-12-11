def factorial(n):
    # Recursive factorial
    if n <= 1:
        return 1
    return n * factorial(n - 1)

print("3! =", factorial(3))
print("5! =", factorial(5))
