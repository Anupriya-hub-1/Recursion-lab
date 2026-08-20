print("Dream Recursion Lab")
print("Two rules of recursion:")
print("1. Call your self with smaller problem each time")
print("2. Have a base case that stops the calls")
print()

def count_up(n):
    if n > 15:
        return
    print(n, end=" ")
    count_up(n + 1)

print("Counting 1 to 15 using recursion:")
count_up(1)
print()
print()

def countdown(n):
    if n == 0:
        print("Liftoff!")
        return 
    print(n, end=" ")
    countdown(n - 1)

print("countdown (builds down, unwinds up):")
countdown(5)
print()

def factorial(n):
    if n == 0 or n == 1:
        return 1
    return n * factorial(n - 1)

print("Factorial using recursion:")
print("factorial(5) =", factorial(5))
print("factorial(4) =", factorial(4))
print("factorial(3) =", factorial(3))
print("factorial(2) =", factorial(2))
print("factorial(1) =", factorial(1))
print("factorial(0) =", factorial(0))
print()

import sys
print("Python recursion limit:", sys.getrecursionlimit(), "calls")

def no_base_case(n):
    print("Call", n, end=" ")
    no_base_case(n + 1)

sys.setrecursionlimit(30)
try:
    no_base_case(1)
except RecursionError:
    print()
    print("RecursionError! Stack overflow -- no base case!")

sys.setrecursionlimit(1000)
print("Rule: Always include a base case in every recursive function!")