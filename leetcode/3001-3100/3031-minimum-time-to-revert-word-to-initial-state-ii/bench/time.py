# LeetCode #3031: Minimum Time to Revert Word to Initial State II -- the
# bench twin of time.kara: the prefix function, every border marked by
# following it down, and the first t whose rest after t * k letters is a
# border, or which leaves nothing.


def minimum_time_to_initial_state(word, k):
    s = word
    n = len(s)
    pi = [0] * n
    for i in range(1, n):
        j = pi[i - 1]
        while j > 0 and s[i] != s[j]:
            j = pi[j - 1]
        if s[i] == s[j]:
            j += 1
        pi[i] = j
    border = [False] * (n + 1)
    b = pi[n - 1]
    while b > 0:
        border[b] = True
        b = pi[b - 1]
    t = 1
    while t * k < n and not border[n - t * k]:
        t += 1
    return t


def main():
    count, n, rounds = 10, 1000000, 3
    seed = 3031

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    cases = []
    for _ in range(count):
        word = "".join("b" if nr() % 8 == 0 else "a" for _ in range(n))
        k = 1 + nr() % 10
        cases.append((word, k))
    check = 0
    for rnd in range(rounds):
        for word, k in cases:
            check = (check * 31 + minimum_time_to_initial_state(word, k) + rnd) % 1000000007
    print(f"{count} words of {n} letters, {rounds} rounds: checksum {check}")


main()
