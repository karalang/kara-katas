# Mirror of value.kara's bench (the ★ arm).

MOD = 1000000007


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def value_after_k_seconds(n, k):
    a = [1] * n
    for _ in range(k):
        for i in range(1, n):
            a[i] = (a[i] + a[i - 1]) % MOD
    return a[n - 1]


def main():
    seed = [3179]
    pairs = []
    for _ in range(48):
        n = 900 + next_random(seed) % 101
        k = 900 + next_random(seed) % 101
        pairs.append((n, k))
    total = 0
    check = 0
    for n, k in pairs:
        value = value_after_k_seconds(n, k)
        total = (total + value) % MOD
        check = (check * 31 + value) % MOD
    print(f"48 pairs of n and k from 900 to 1000: value sum {total}, checksum {check}")


main()
