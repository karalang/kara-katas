#!/usr/bin/env python3
# Bench for LeetCode #3664: the star arm on
# 2000 decks of 100 cards generated in the
# loop. The LCG seeded 3664 -- state = (state
# * 1103515245 + 12345) % 2147483648 --
# continues across decks; each deck draws x
# uniform over 'a'..'j', then 100 cards with
# both letters uniform over 'a'..'j', so about
# a fifth of the cards are relevant and the
# counting pass, the two ten-slot tables and
# the wildcard-split loop all do real work on
# every deck. Generation is inside the timed
# region for every implementation. The sink
# folds every answer as check = (check * 131 +
# answer) % 1000000007 and prints "2000 cases:
# checksum N".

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


def main():
    state = 3664
    check = 0
    for _case in range(2000):
        state = (state * 1103515245
                 + 12345) % 2147483648
        x = chr(97 + state % 10)
        cards = []
        for _i in range(100):
            state = (state * 1103515245
                     + 12345) % 2147483648
            a = state % 10
            state = (state * 1103515245
                     + 12345) % 2147483648
            b = state % 10
            cards.append(chr(97 + a)
                         + chr(97 + b))
        ans = score(cards, x)
        check = (check * 131 + ans) \
            % 1000000007
    print(f"2000 cases: checksum {check}")


if __name__ == "__main__":
    main()
