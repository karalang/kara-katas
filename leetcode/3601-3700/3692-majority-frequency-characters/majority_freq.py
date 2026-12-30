# LeetCode #3692: Majority Frequency
# Characters -- the star arm mirrored in
# Python. Given a string s of lowercase
# English letters, return the characters of
# the majority frequency group -- the group
# of distinct characters sharing one exact
# frequency k with the most distinct
# characters, ties broken toward the larger
# k -- in sorted order. The output is
# byte-identical to the Kara arms.
#


def majority_freq(s):
    n = len(s)
    if n == 0:
        return ""
    counts = [0] * 26
    other = {}
    for c in s:
        idx = ord(c) - 97
        if 0 <= idx < 26:
            counts[idx] += 1
        else:
            other[c] = other.get(c, 0) + 1
    groups = [0] * (n + 1)
    for i in range(26):
        if counts[i] > 0:
            groups[counts[i]] += 1
    for copies in other.values():
        groups[copies] += 1
    best_k = 0
    best_size = 0
    for k in range(1, len(groups)):
        if groups[k] > best_size or (
                groups[k] == best_size
                and groups[k] > 0):
            best_size = groups[k]
            best_k = k
    picked = [chr(97 + i) for i in range(26)
              if counts[i] == best_k]
    picked += [c for c, copies
               in other.items()
               if copies == best_k]
    return "".join(sorted(picked))


def fold(check, val):
    return (check * 131 + val) % 1000000007


def fold_result(check, ans):
    check = fold(check, len(ans))
    for c in ans:
        check = fold(check, ord(c))
    return check


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def big_case(rng):
    return "".join(
        chr(97 + rng.next() % 26)
        for _ in range(100))


def random_case(rng):
    n = 1 + rng.next() % 20
    return "".join(
        chr(97 + rng.next() % 5)
        for _ in range(n))


def main():
    cases = [
        "aaabbbccdddde",
        "abcd",
        "pfpfgi",
        "",
        "a",
        "z",
        "aa",
        "zyx",
        "aabb",
        "aab",
        "abb",
        "abcab",
        "aaabbbcc",
        "aabbccdd",
        "abcdabcd",
        "abcdefghijklmnopqrstuvwxyz",
        "zzzyyyxxw",
        "mississippi",
        "banana",
        "bookkeeper",
        "aabbbcccc",
        "aaabbc",
        "zyzzy",
        "aaaaaaaaaa",
        "abcdeabcdeabc",
        "aabbccddee",
        "abccdd",
        "abbbcc",
    ]
    print(" ".join(
        "[" + majority_freq(s) + "]"
        for s in cases))
    rng = Lcg(3692)
    big = 0
    for _ in range(200):
        big = fold_result(
            big, majority_freq(big_case(rng)))
    print(f"big case: checksum {big}")
    rng = Lcg(3692)
    check = 0
    for _ in range(1000):
        check = fold_result(
            check,
            majority_freq(random_case(rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
