# LeetCode #2961: Double Modular Exponentiation -- mirror of double.kara
# (★): ((a^b % 10)^c) % m by two square-and-multiply powers.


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


def random_variables(n, top):
    return [[1 + next_random() % top for _ in range(4)] for _ in range(n)]


def fmt(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    first = [[2, 3, 3, 10], [3, 3, 3, 1], [6, 1, 1, 4]]
    second = [[39, 3, 1000, 1000]]
    print(f"{fmt(get_good_indices(first, 2))} {fmt(get_good_indices(second, 17))}")
    wide = random_variables(100, 1000)
    print(fmt([len(get_good_indices(wide, t)) for t in range(10)]))
    total = 0
    check = 0
    for _ in range(5000):
        n = 1 + next_random() % 100
        top = [10, 1000][next_random() % 2]
        variables = random_variables(n, top)
        target = next_random() % 10
        good = get_good_indices(variables, target)
        total += len(good)
        for i in good:
            check = (check * 31 + i) % 1000000007
        check = (check * 31 + len(good)) % 1000000007
    print(f"5000 random cases: {total} good, checksum {check}")


main()
