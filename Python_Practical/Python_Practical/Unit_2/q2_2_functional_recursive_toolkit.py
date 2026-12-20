"""
Name: Suraj kumar
Roll Number: RU-25-11497
Unit: Unit 2 - Python Collections, Modules & Functions
Question Number: 2.2 - Functional Data Pipeline & Recursive Toolkit
"""

# Global counter to demonstrate local vs global scope
TOTAL_OPERATIONS = 0


def increment_ops(count: int = 1) -> None:
    global TOTAL_OPERATIONS
    TOTAL_OPERATIONS += count


def fib_recursive(n: int) -> int:
    if n <= 1:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)


def factorial_recursive(n: int) -> int:
    if n <= 1:
        return 1
    return n * factorial_recursive(n - 1)


def recursive_sum(nums: list) -> float:
    if not nums:
        return 0
    return nums[0] + recursive_sum(nums[1:])


def binary_search_recursive(arr: list, target: int, low: int, high: int) -> int:
    if low > high:
        return -1
    mid = (low + high) // 2
    if arr[mid] == target:
        return mid
    elif arr[mid] > target:
        return binary_search_recursive(arr, target, low, mid - 1)
    return binary_search_recursive(arr, target, mid + 1, high)


def greet_user(name: str = "Student", role: str = "Learner") -> str:
    local_msg = f"Hello, {name}! Role: {role}"
    increment_ops()
    return local_msg


def functional_pipeline(nums: list, discount_rate: float = 0.10) -> dict:
    # Remove negative numbers
    positives = list(filter(lambda x: x >= 0, nums))
    # Extract even integers
    evens = list(filter(lambda x: x % 2 == 0, positives))
    # Compute discounted values
    discounted = list(map(lambda x: round(x * (1 - discount_rate), 2), positives))
    # Compute squared values of evens
    squared_evens = list(map(lambda x: x ** 2, evens))
    increment_ops()
    return {
        "positives": positives,
        "evens": evens,
        "discounted": discounted,
        "squared_evens": squared_evens,
    }


def main():
    while True:
        print(f"\n=== Functional & Recursive Toolkit (Ops executed: {TOTAL_OPERATIONS}) ===")
        print("1. Recursive Fibonacci Sequence")
        print("2. Recursive Factorial")
        print("3. Recursive List Sum & Binary Search")
        print("4. Default & Keyword Arguments Demo")
        print("5. Lambda / Filter / Map Data Pipeline")
        print("6. Exit")

        choice = input("Enter choice (1-6): ").strip()
        if choice == "6":
            print(f"Total operations executed: {TOTAL_OPERATIONS}. Exiting.")
            break
        elif choice == "1":
            n = int(input("How many Fibonacci terms? ").strip())
            seq = [fib_recursive(i) for i in range(n)]
            increment_ops()
            print("Fibonacci Sequence:", seq)
        elif choice == "2":
            n = int(input("Enter non-negative integer for factorial: ").strip())
            increment_ops()
            print(f"{n}! = {factorial_recursive(n)}")
        elif choice == "3":
            raw = input("Enter integers separated by spaces: ").strip()
            nums = [int(x) for x in raw.split()]
            print("Recursive Sum:", recursive_sum(nums))
            sorted_nums = sorted(nums)
            target = int(input(f"Enter target to search in sorted list {sorted_nums}: ").strip())
            idx = binary_search_recursive(sorted_nums, target, 0, len(sorted_nums) - 1)
            increment_ops()
            print(f"Target found at index {idx}" if idx != -1 else "Target not found.")
        elif choice == "4":
            print(greet_user())
            print(greet_user(role="Developer", name="Aarav"))
        elif choice == "5":
            raw = input("Enter numbers (can include negatives) separated by spaces: ").strip()
            nums = [int(x) for x in raw.split()]
            result = functional_pipeline(nums, discount_rate=0.10)
            for k, v in result.items():
                print(f"  {k}: {v}")
        else:
            print("Invalid choice!")


if __name__ == "__main__":
    main()
