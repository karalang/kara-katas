# LeetCode #2954: Count the Number of Infection Sequences -- Python mirror of
# infect.kara (★): (healthy)! over each gap's size!, times 2^(size - 1)
# for each gap with sick on both sides, factorials tabled once.
P = 1000000007


def number_of_sequence(n, sick):
    fact = [1] * (n + 1)
    for i in range(1, n + 1):
        fact[i] = fact[i - 1] * i % P
    inv_fact = [1] * (n + 1)
    inv_fact[n] = pow(fact[n], P - 2, P)
    for i in range(n, 0, -1):
        inv_fact[i - 1] = inv_fact[i] * i % P
    m = len(sick)
    ways = fact[n - m]
    ways = ways * inv_fact[sick[0]] % P
    ways = ways * inv_fact[n - 1 - sick[m - 1]] % P
    for t in range(1, m):
        gap = sick[t] - sick[t - 1] - 1
        if gap > 0:
            ways = ways * inv_fact[gap] % P * pow(2, gap - 1, P) % P
    return ways


seed = 2954


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, rounds, n = 50, 2, 100000
    cases = []
    for _ in range(count):
        sick = [i for i in range(n) if next_random() % 50 == 0]
        if not sick:
            sick.append(0)
        cases.append(sick)
    check = 0
    for rnd in range(rounds):
        for sick in cases:
            check = (check * 31 + number_of_sequence(n, sick) + rnd) % 1000000007
    print(f"{count} rows of {n} children, {rounds} rounds: checksum {check}")


main()
