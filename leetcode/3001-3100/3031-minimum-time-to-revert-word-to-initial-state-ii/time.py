# LeetCode #3031: Minimum Time to Revert Word to Initial State II -- the
# Python mirror of time.kara: the prefix function, every border marked
# by following it down, and the first t whose rest after t * k letters
# is a border, or which leaves nothing.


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
    first = minimum_time_to_initial_state("abacaba", 3)
    second = minimum_time_to_initial_state("abacaba", 4)
    third = minimum_time_to_initial_state("abcbabcd", 2)
    print(f"{first} {second} {third}")
    seed = 3031

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    same = "a" * 1000000
    last = "a" * 999999 + "b"
    turns = "ab" * 500000
    scattered = "".join("a" if nr() % 2 == 0 else "b" for _ in range(1000000))
    long_line = [
        minimum_time_to_initial_state(same, 1),
        minimum_time_to_initial_state(last, 1),
        minimum_time_to_initial_state(turns, 3),
        minimum_time_to_initial_state(scattered, 7),
    ]
    print(f"{long_line[0]} {long_line[1]} {long_line[2]} {long_line[3]}")
    letters = "abcdefghijklmnopqrstuvwxyz"
    total = 0
    check = 0
    for _ in range(20000):
        alphabet = [1, 2, 26][nr() % 3]
        n = 1 + nr() % 50
        word = "".join(letters[nr() % alphabet] for _ in range(n))
        k = 1 + nr() % n
        time = minimum_time_to_initial_state(word, k)
        total += time
        check = (check * 31 + time) % 1000000007
    print(f"20000 random words: total time {total}, checksum {check}")


main()
