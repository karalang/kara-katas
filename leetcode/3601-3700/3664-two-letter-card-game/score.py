#!/usr/bin/env python3
# LeetCode #3664: Two-Letter Card Game --
# Python mirror of the star arm. Relevant
# cards split into left (x first), right
# (x second) and the xx wildcards; left
# and right cards are never compatible,
# xx pairs with either side but not with
# itself. A group with k allocated
# wildcards pairs min(total // 2,
# total - max_count) times, and every
# split of the wildcards between the
# groups is tried. The output is
# byte-identical to the Kara arms.


def group_pairs(counts, extra):
    total = extra + sum(counts)
    biggest = max([extra] + counts)
    return min(total // 2, total - biggest)


def score(cards, x):
    left = [0] * 10
    right = [0] * 10
    both = 0
    for a, b in cards:
        if a == x and b == x:
            both += 1
        elif a == x:
            left[ord(b) - 97] += 1
        elif b == x:
            right[ord(a) - 97] += 1
    return max(
        group_pairs(left, k)
        + group_pairs(right, both - k)
        for k in range(both + 1))


def fold(check, ans):
    return (check * 131 + ans) % 1000000007


class Lcg:
    def __init__(self, seed):
        self.seed = seed

    def next(self):
        self.seed = (self.seed * 1103515245
                     + 12345) % 2147483648
        return self.seed // 65536


def gen_deck(rng, n):
    x = chr(97 + rng.next() % 3)
    cards = []
    for _ in range(n):
        a = rng.next() % 3
        b = rng.next() % 3
        cards.append(chr(97 + a) + chr(97 + b))
    return cards, x


def random_case(rng):
    n = 2 + rng.next() % 9
    return gen_deck(rng, n)


def main():
    cases = [
        (["aa", "ab", "ba", "ac"], "a"),
        (["aa", "ab", "ba"], "a"),
        (["aa", "ab", "ba", "ac"], "b"),
        (["ab", "ba"], "a"),
        (["aa", "aa"], "a"),
        (["ab", "ac"], "a"),
        (["ba", "ca"], "a"),
        (["ab", "ba", "ac", "ca"], "a"),
        (["ab", "ab", "ac"], "a"),
        (["ab", "ab", "ab", "ac", "ad"], "a"),
        (["aa", "ab", "ac"], "a"),
        (["aa", "aa", "ab", "ac"], "a"),
        (["aa", "ab", "ba"], "b"),
        (["bc", "cb"], "a"),
        (["aj", "ja", "aj", "ja"], "a"),
        (["aj", "ah", "ai", "ag"], "a"),
        (["ja", "ha", "ia", "ga"], "a"),
        (["aa", "aa", "aa", "ab", "ba"], "a"),
        (["ab", "ac", "ad", "ae", "af", "ag", "ah", "ai", "aj"], "a"),
        (["ba", "ca", "da", "ea", "fa", "ga", "ha", "ia", "ja"], "a"),
        (["ab", "ab", "ba", "ba", "aa"], "a"),
        (["jj", "ja", "aj"], "j"),
        (["ab", "ac", "ba", "ca", "aa", "aa"], "a"),
        (["ab", "ab", "ab", "ba", "ba", "ba"], "a"),
        (["aa", "bb", "ab", "ba"], "a"),
        (["aa", "bb", "ab", "ba"], "b"),
    ]
    print(" ".join(str(score(cards, x))
                   for cards, x in cases))
    rng = Lcg(3664)
    big = 0
    for _ in range(200):
        cards, x = gen_deck(rng, 12)
        big = fold(big, score(cards, x))
    print(f"big case: checksum {big}")
    rng = Lcg(3664)
    check = 0
    for _ in range(1000):
        cards, x = random_case(rng)
        check = fold(check, score(cards, x))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
