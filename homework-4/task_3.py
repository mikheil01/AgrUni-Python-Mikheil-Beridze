def gcd(a, b):
    if not (1 <= a <= 10000 and 1 <= b <= 10000):
        return None

    x, y = a, b
    while y != 0:
        x, y = y, x % y
    return x


def print_lcm(a, b):
    if not (1 <= a <= 10000 and 1 <= b <= 10000):
        print("Error: Numbers must be natural numbers up to 10000.")
        return

    divisor = gcd(a, b)
    lcm_value = (a * b) // divisor
    print(f"LCM of {a} and {b} is {lcm_value}.")


print_lcm(1000, 400)
print_lcm(500, 50)
print_lcm(12, 18)
print_lcm(10000, 17)