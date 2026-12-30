def is_prime(n):
    if n <= 1:
        return False
    if n <= 3:
        return True
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:

            return False
    return True


test_numbers = [1, 2, 7, 10, 17, 25, 29,37]

for num in test_numbers:
    print(f"{num} -> {is_prime(num)}")