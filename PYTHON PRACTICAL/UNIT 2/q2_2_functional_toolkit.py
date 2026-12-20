# Name: HARSHIT SHUKLA
# Roll No: RU-25-10563
# Unit: 2
# Question: 2.2 - Functional Data Pipeline & Recursive Toolkit

operations_count = 0   # global variable to track total operations


def track():
    global operations_count
    operations_count += 1


# ---------- (a) Recursion ----------
def fibonacci(n):
    track()
    return n if n < 2 else fibonacci(n - 1) + fibonacci(n - 2)


def factorial(n):
    track()
    return 1 if n <= 1 else n * factorial(n - 1)


def list_sum(lst):
    track()
    return 0 if not lst else lst[0] + list_sum(lst[1:])


def binary_search(lst, target, low=0, high=None):
    track()
    if high is None:
        high = len(lst) - 1
    if low > high:
        return -1
    mid = (low + high) // 2
    if lst[mid] == target:
        return mid
    if lst[mid] < target:
        return binary_search(lst, target, mid + 1, high)
    return binary_search(lst, target, low, mid - 1)


# ---------- (b) Arguments & scope ----------
def final_price(price, tax=5, discount=0):
    """Default arguments: tax% and discount% are optional."""
    track()
    local_total = price + price * tax / 100 - price * discount / 100   # local scope
    return round(local_total, 2)


def read_numbers(prompt):
    while True:
        try:
            return [float(x) for x in input(prompt).replace(",", " ").split()]
        except ValueError:
            print("  Please enter numbers only.")


def menu_recursion():
    n = int(input("Enter n (0-25): "))
    print(f"Fibonacci series: {[fibonacci(i) for i in range(n + 1)]}")
    print(f"Factorial({n}) = {factorial(n)}")
    nums = [int(x) for x in input("Enter integers (space separated): ").split()]
    print("Recursive sum:", list_sum(nums))
    nums_sorted = sorted(nums)
    target = int(input("Search value: "))
    idx = binary_search(nums_sorted, target)
    print(f"Sorted list: {nums_sorted}")
    print(f"Binary search -> index {idx}" if idx != -1 else "Binary search -> not found")


def menu_arguments():
    price = float(input("Enter price: "))
    print("Default args       :", final_price(price))
    print("Positional + tax   :", final_price(price, 18))
    print("Keyword args       :", final_price(price, discount=10, tax=12))
    print("Total operations executed so far (global):", operations_count)


def menu_pipeline():
    data = read_numbers("Enter numbers (space/comma separated): ")
    cleaned = list(filter(lambda x: x >= 0, data))                 # remove negatives
    evens = list(filter(lambda x: x % 2 == 0, map(int, cleaned)))  # extract evens
    discounted = list(map(lambda x: round(x * 0.9, 2), cleaned))   # 10% discount
    squared = list(map(lambda x: x ** 2, cleaned))
    print("Original   :", data)
    print("No negatives:", cleaned)
    print("Evens      :", evens)
    print("Discounted :", discounted)
    print("Squared    :", squared)


def main():
    while True:
        print("\n=== TOOLKIT ===\n1. Recursion\n2. Arguments & Scope\n3. Lambda/Map/Filter pipeline\n0. Exit")
        ch = input("Choice: ").strip()
        try:
            if ch == "1":
                menu_recursion()
            elif ch == "2":
                menu_arguments()
            elif ch == "3":
                menu_pipeline()
            elif ch == "0":
                print("Total operations executed:", operations_count)
                break
            else:
                print("Invalid choice.")
        except ValueError:
            print("  Invalid input, try again.")


if __name__ == "__main__":
    main()