# LeetCode #3029: Minimum Time to Revert Word to Initial State I -- the
# bench twin of revert.kara: the first t whose rest after t * k letters
# is the word's own start, or which leaves nothing.


def minimum_time_to_initial_state(word, k):
    letters = list(word)
    n = len(letters)
    t = 1
    while t * k < n and letters[t * k:] != letters[:n - t * k]:
        t += 1
    return t


def main():
    count, n, rounds = 200000, 50, 10
    seed = 3029

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    cases = []
    for _ in range(count):
        word = "".join("ab"[nr() % 2] for _ in range(n))
        k = 1 + nr() % 5
        cases.append((word, k))
    check = 0
    for rnd in range(rounds):
        for word, k in cases:
            check = (check * 31 + minimum_time_to_initial_state(word, k) + rnd) % 1000000007
    print(f"{count} words of {n} letters, {rounds} rounds: checksum {check}")


main()
