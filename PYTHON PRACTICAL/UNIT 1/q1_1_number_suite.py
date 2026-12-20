# Name: HARSHIT SHUKLA
# Roll No: RU-25-10563
# Unit: 1
# Question: 1.1 - Menu-Driven Number Theory & Pattern Suite


def get_int(prompt, minimum=None):
    """Read an int with explicit type casting and validation."""
    while True:
        raw = input(prompt).strip()
        try:
            value = int(raw)          # explicit type casting str -> int
        except ValueError:
            print("  Invalid input: please enter a whole number.")
            continue
        if minimum is not None and value < minimum:
            print(f"  Number must be >= {minimum}.")
            continue
        return value


def prime_factors(n):
    factors = []
    d = 2
    while d * d <= n:
        while n % d == 0:
            factors.append(d)
            n //= d
        d += 1
    if n > 1:
        factors.append(n)
    return factors


def option_prime():
    n = get_int("Enter a number (>= 2): ", 2)
    factors = prime_factors(n)
    print(f"  Prime factors of {n}: {factors}")
    print(f"  {n} is {'a PRIME' if len(factors) == 1 else 'NOT a prime'} number.")


def option_armstrong_palindrome():
    n = get_int("Enter a non-negative number: ", 0)
    digits = str(n)
    power = len(digits)
    total = sum(int(d) ** power for d in digits)
    print(f"  Armstrong: {'Yes' if total == n else 'No'} (digit-power sum = {total})")
    print(f"  Palindrome: {'Yes' if digits == digits[::-1] else 'No'}")


def option_gcd_lcm():
    a = get_int("Enter first number (>0): ", 1)
    b = get_int("Enter second number (>0): ", 1)
    x, y = a, b
    while y != 0:
        x, y = y, x % y               # Euclid using the % operator
    gcd = x
    lcm = (a * b) // gcd
    print(f"  GCD({a}, {b}) = {gcd}")
    print(f"  LCM({a}, {b}) = {lcm}")


def option_pyramid():
    rows = get_int("Number of rows (1-15): ", 1)
    for i in range(1, rows + 1):
        line = ""
        for _ in range(rows - i):
            line += "  "
        for j in range(1, i + 1):
            line += f"{j:<2}"
        for j in range(i - 1, 0, -1):
            line += f"{j:<2}"
        print(line)


def main():
    while True:
        print("\n===== NUMBER THEORY & PATTERN SUITE =====")
        print("1. Prime factors & prime check")
        print("2. Armstrong & Palindrome check")
        print("3. GCD / LCM")
        print("4. Numeric pyramid pattern")
        print("5. (Future option - coming soon)")
        print("0. Exit")
        choice = input("Choose an option: ").strip()

        if choice not in {"0", "1", "2", "3", "4", "5"}:
            print("  Invalid choice! Try again.")
            continue                   # re-prompt on invalid choice
        if choice == "0":
            print("Goodbye!")
            break                      # exit the loop
        if choice == "1":
            option_prime()
        elif choice == "2":
            option_armstrong_palindrome()
        elif choice == "3":
            option_gcd_lcm()
        elif choice == "4":
            option_pyramid()
        elif choice == "5":
            pass                       # placeholder for a future feature


if __name__ == "__main__":
    main()