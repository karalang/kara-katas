# LeetCode #2954: Count the Number of Infection Sequences -- mirror of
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
    print(f"{number_of_sequence(5, [0, 4])} {number_of_sequence(4, [1])}")
    spread = [i * 1000 + 7 for i in range(100)]
    print(f"{number_of_sequence(100000, spread)} {number_of_sequence(100000, [0])}")
    total = 0
    check = 0
    for _ in range(20000):
        n = 2 + next_random() % 59
        odds = [2, 5, 20][next_random() % 3]
        sick = [i for i in range(n) if next_random() % odds == 0]
        if not sick:
            sick.append(next_random() % n)
        ways = number_of_sequence(n, sick)
        total = (total + ways) % P
        check = (check * 31 + ways) % P
    print(f"20000 random cases: total {total}, checksum {check}")


main()
