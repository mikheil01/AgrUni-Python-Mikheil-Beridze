def print_gcd(a, b):

    if not (1 <= a <= 10000 and 1 <= b <= 10000):
        print("Error: Numbers must be natural numbers up to 10000.")
        return

    x, y = a, b
    while y != 0:
        x, y = y, x % y

    print(f"GCD of {a} and {b} is {x}.")



print_gcd(1000, 400)
print_gcd(10000, 17)
print_gcd(48, 18)
print_gcd(1594, 4286)