# LeetCode #3713: Longest Balanced
# Substring I -- the star arm mirrored in
# Python. Expand from each left edge
# keeping frequencies, the distinct count
# and the maximum frequency; balanced
# exactly when max_freq * distinct equals
# the length. The output is
# byte-identical to the Kara arms.


def longest_balanced(s):
    n = len(s)
    best = 0
    for i in range(n):
        freq = [0] * 26
        distinct = 0
        max_freq = 0
        for j in range(i, n):
            c = ord(s[j]) - 97
            if freq[c] == 0:
                distinct += 1
            freq[c] += 1
            if freq[c] > max_freq:
                max_freq = freq[c]
            length = j - i + 1
            if (max_freq * distinct == length
                    and length > best):
                best = length
    return best


def fold(check, val):
    return (check * 131 + val) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def gen_string(length, alpha, rng):
    letters = "abcdefghijklmnopqrstuvwxyz"
    return "".join(letters[rng.next() % alpha]
                   for _ in range(length))


def main():
    cases = ["abbac", "zzabccy", "aba", "a",
             "aa", "abc", "abca", "aabbcc",
             "aaabbb", "abccba", "zzz", "abab",
             "aabbaa", "abcabc", "", "z",
             "abcd", "aab", "baa"]
    print(" ".join(str(longest_balanced(c))
                   for c in cases))
    rng = Lcg(3713)
    big = 0
    for _ in range(200):
        big = fold(big, longest_balanced(
            gen_string(60, 6, rng)))
    print(f"big case: checksum {big}")
    rng = Lcg(3713)
    check = 0
    for _ in range(1000):
        length = 1 + rng.next() % 20
        check = fold(check, longest_balanced(
            gen_string(length, 4, rng)))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
