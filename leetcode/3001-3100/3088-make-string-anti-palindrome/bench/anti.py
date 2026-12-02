# LeetCode #3088 bench -- the ★ arm's mirror: the letters sorted, and
# each place from the middle on that faces its own letter swapped past
# the run.


def make_anti_palindrome(s):
    t = sorted(s)
    n = len(t)
    m = n // 2
    i = m
    j = m
    while j < n and t[j] == t[m]:
        j += 1
    while i < n and t[i] == t[n - 1 - i]:
        if j >= n:
            return "-1"
        t[i], t[j] = t[j], t[i]
        i += 1
        j += 1
    return "".join(t)


def main():
    count, size = 50, 200000
    letters = "abc"
    seed = 3088

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    cases = ["".join(letters[nr() % 3] for _ in range(size)) for _ in range(count)]
    check = 0
    for s in cases:
        for b in make_anti_palindrome(s).encode():
            check = (check * 131 + b) % 1000000007
    print(f"{count} strings of {size} letters: checksum {check}")


main()
