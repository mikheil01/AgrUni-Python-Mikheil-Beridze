import math
import random


def estimate_pi(n):
    if n <= 0:
        print("Error: n must be a natural number.")
        return

    counter = 0

    for _ in range(n):
        a = random.random()
        b = random.random()

        if math.sqrt(a**2 + b**2) <= 1:
            counter += 1

    print(4 * counter / n)



estimate_pi(10)
estimate_pi(1000)
estimate_pi(100000)
estimate_pi(10000000)