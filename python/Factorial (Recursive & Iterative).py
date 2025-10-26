# Recursive
def factorial_recursive(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial_recursive(n-1)

# Iterative
def factorial_iterative(n):
    result = 1
    for i in range(2, n+1):
        result *= i
    return result

n = 5
print("Factorial Recursive:", factorial_recursive(n))
print("Factorial Iterative:", factorial_iterative(n))
