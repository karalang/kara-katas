# Mirror of value.kara (the ★ arm) and its harness.

MOD = 1000000007


def value_after_k_seconds(n, k):
    a = [1] * n
    for _ in range(k):
        for i in range(1, n):
            a[i] = (a[i] + a[i - 1]) % MOD
    return a[n - 1]


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def main():
    examples = [(4, 5), (5, 3), (1, 1000), (1000, 1), (1000, 1000)]
    answers = [value_after_k_seconds(n, k) for n, k in examples]
    print("[" + ", ".join(str(a) for a in answers) + "]")
    seed = [3179]
    total = 0
    check = 0
    for t in range(3300):
        top = 1000 if t < 300 else 30
        n = 1 + next_random(seed) % top
        k = 1 + next_random(seed) % top
        value = value_after_k_seconds(n, k)
        total = (total + value) % 1000000007
        check = (check * 31 + value) % 1000000007
    print(f"3300 random pairs: value sum {total}, checksum {check}")


main()
