# LeetCode #2961: Double Modular Exponentiation -- Python mirror of
# double.kara (★): ((a^b % 10)^c) % m by two square-and-multiply powers.


def power_mod(base, exp, modulus):
    result = 1 % modulus
    b = base % modulus
    e = exp
    while e > 0:
        if e % 2 == 1:
            result = result * b % modulus
        b = b * b % modulus
        e //= 2
    return result


def get_good_indices(variables, target):
    return [i for i, v in enumerate(variables) if power_mod(power_mod(v[0], v[1], 10), v[2], v[3]) == target]


seed = 2961


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, rounds = 10000, 3
    cases = []
    for _ in range(count):
        variables = [[1 + next_random() % 1000 for _ in range(4)] for _ in range(100)]
        target = next_random() % 10
        cases.append((variables, target))
    check = 0
    for rnd in range(rounds):
        for variables, target in cases:
            for i in get_good_indices(variables, target):
                check = (check * 31 + i + rnd) % 1000000007
    print(f"{count} lists of 100 variables, {rounds} rounds: checksum {check}")


main()
