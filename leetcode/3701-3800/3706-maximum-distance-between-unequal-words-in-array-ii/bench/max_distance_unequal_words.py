# Bench for LeetCode #3706: the star arm on
# 2000 cases generated in the loop. The LCG
# seeded 3706 -- state = (state * 1103515245 +
# 12345) % 2147483648, draw = state / 65536 --
# continues across cases. Each case is 2000
# copies of one 32-character pool word with a
# single differing pool word near the middle:
# pos = 900 + draw % 201, then the differing
# word is pool[1 + draw % 3]; the pool words
# differ only in their last character, so
# every comparison scans the full word. This
# is the hard shape for the star arm -- the
# ends agree and the only differing word is
# interior, so both inward scans run about
# half the array instead of stopping at an
# end -- and the answer is max(pos + 1,
# 2000 - pos). Generation is inside the timed
# region for every implementation: each case
# builds its list by appending the pool
# word 2000 times (Python shares the pool
# entries; Kara and Rust clone them into
# owned strings), then assigns the differing
# word. The sink folds each
# answer with fold(check, ans), where
# fold(check, v) = (check * 131 + v) %
# 1000000007 -- ans is at most 2000, so the
# fold is exact in i64 -- and prints "2000
# cases: checksum N".
#


POOL = [
    "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa",
    "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaab",
    "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaac",
    "aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaad",
]


def max_distance_unequal_words(words):
    n = len(words)
    if n < 2:
        return 0
    if words[0] != words[n - 1]:
        return n
    j = n - 1
    while j > 0 and words[j] == words[0]:
        j -= 1
    if j == 0:
        return 0
    i = 0
    while words[i] == words[n - 1]:
        i += 1
    return max(j + 1, n - i)


def fold(check, val):
    return (check * 131 + val) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def main():
    rng = Lcg(3706)
    check = 0
    for _ in range(2000):
        pos = 900 + rng.next() % 201
        diff = 1 + rng.next() % 3
        words = []
        for _i in range(2000):
            words.append(POOL[0])
        words[pos] = POOL[diff]
        check = fold(
            check,
            max_distance_unequal_words(words))
    print(f"2000 cases: checksum {check}")


if __name__ == "__main__":
    main()
