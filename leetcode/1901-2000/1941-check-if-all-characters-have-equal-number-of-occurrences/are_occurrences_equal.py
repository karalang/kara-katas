# LeetCode #1941: Check if All Characters Have Equal Number of Occurrences -- the ★ arm in Python


def are_occurrences_equal(s):
    # each letter counted in an array of 26, and every count that is not
    # zero the same as the first such
    counts = [0] * 26
    for b in s.encode():
        counts[b - ord("a")] += 1
    seen = 0
    for c in counts:
        if c == 0:
            continue
        if seen != 0 and c != seen:
            return False
        seen = c
    return True


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def letters(n, k):
    return "".join(chr(ord("a") + next_random() % k) for _ in range(n))


def b(x):
    return "true" if x else "false"


def main():
    global seed
    print(b(are_occurrences_equal("abacbc")), b(are_occurrences_equal("aaabb")))
    print(" ".join(b(are_occurrences_equal(s)) for s in ["a", "ab", "aab", "abcabcabc", "zzzz"]))
    seed = 1941
    all_ = []
    for _ in range(38):
        for k in range(26):
            all_.append(chr(ord("a") + k))
    for i in range(len(all_) - 1, 0, -1):
        j = next_random() % (i + 1)
        all_[i], all_[j] = all_[j], all_[i]
    even = "".join(all_)
    all_[0] = "b" if all_[0] == "a" else "a"
    odd = "".join(all_)
    print(f"the most: {b(are_occurrences_equal('a' * 1000))} {b(are_occurrences_equal(even))} {b(are_occurrences_equal(odd))}")
    equal = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random() % 12
        k = 1 + next_random() % 4
        got = are_occurrences_equal(letters(n, k))
        if got:
            equal += 1
        check = (check * 31 + (2 if got else 1)) % 1000000007
    print(f"3000 random cases: {equal} equal, checksum {check}")


main()
