"""
Name: Suraj kumar
Roll Number: RU-25-11497
Unit: Unit 1 - Python Fundamentals, Strings & Tuples
Question Number: 1.1 - Menu-Driven Number Theory & Pattern Suite
"""

import math


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def prime_factors(n: int) -> list:
    factors = []
    temp = abs(n)
    d = 2
    while d * d <= temp:
        while temp % d == 0:
            factors.append(d)
            temp //= d
        d += 1
    if temp > 1:
        factors.append(temp)
    return factors


def is_armstrong(n: int) -> bool:
    if n < 0:
        return False
    digits = [int(ch) for ch in str(n)]
    power = len(digits)
    return sum(d ** power for d in digits) == n


def is_palindrome(n: int) -> bool:
    s = str(abs(n))
    return s == s[::-1]


def compute_gcd(a: int, b: int) -> int:
    a, b = abs(a), abs(b)
    while b != 0:
        a, b = b, a % b
    return a


def compute_lcm(a: int, b: int) -> int:
    if a == 0 or b == 0:
        return 0
    return abs(a * b) // compute_gcd(a, b)


def print_numeric_pyramid(rows: int) -> None:
    for i in range(1, rows + 1):
        print(" " * (rows - i) * 2, end="")
        for j in range(1, i + 1):
            print(f"{j} ", end="")
        for j in range(i - 1, 0, -1):
            print(f"{j} ", end="")
        print()


def main():
    while True:
        print("\n=== Number Theory & Pattern Suite ===")
        print("1. Prime Check & Prime Factors")
        print("2. Armstrong & Palindrome Verification")
        print("3. GCD & LCM Calculation")
        print("4. Nested-Loop Numeric Pyramid Pattern")
        print("5. Future Option (Placeholder)")
        print("6. Exit")

        choice = input("Enter your choice (1-6): ").strip()

        if choice not in {"1", "2", "3", "4", "5", "6"}:
            print("Invalid choice! Please select a number between 1 and 6.")
            continue

        if choice == "6":
            print("Exiting program. Goodbye!")
            break

        elif choice == "5":
            # Placeholder for future feature
            pass
            print("Option 5 is reserved for a future feature.")

        elif choice == "1":
            try:
                num = int(input("Enter a positive integer: ").strip())
                if num < 1:
                    print("Please enter an integer >= 1.")
                    continue
                print(f"{num} is Prime: {is_prime(num)}")
                print(f"Prime factors of {num}: {prime_factors(num)}")
            except ValueError:
                print("Invalid input! Please enter a valid integer.")

        elif choice == "2":
            try:
                num = int(input("Enter a non-negative integer: ").strip())
                if num < 0:
                    print("Please enter a non-negative integer.")
                    continue
                print(f"{num} is Armstrong: {is_armstrong(num)}")
                print(f"{num} is Palindrome: {is_palindrome(num)}")
            except ValueError:
                print("Invalid input! Please enter a valid integer.")

        elif choice == "3":
            try:
                a = int(input("Enter first integer: ").strip())
                b = int(input("Enter second integer: ").strip())
                print(f"GCD({a}, {b}) = {compute_gcd(a, b)}")
                print(f"LCM({a}, {b}) = {compute_lcm(a, b)}")
            except ValueError:
                print("Invalid input! Please enter valid integers.")

        elif choice == "4":
            try:
                rows = int(input("Enter number of rows (1-15): ").strip())
                if not (1 <= rows <= 15):
                    print("Please enter rows between 1 and 15.")
                    continue
                print_numeric_pyramid(rows)
            except ValueError:
                print("Invalid input! Please enter a valid integer.")


if __name__ == "__main__":
    main()
