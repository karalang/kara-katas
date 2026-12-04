# LeetCode #3389 -- mirrors good.kara: every letter ends at 0 or at a
# common count t; for each t, the letters walked in order, a letter short
# of t able to take the excess of the letter before it at the larger of
# the two, not their sum.


def make_string_good(s):
    counts = [0] * 26
    for b in s.encode():
        counts[b - ord('a')] += 1
    top = max(counts)
    best = None
    for t in range(1, top + 1):
        two_back, one_back = 0, 0
        for i in range(26):
            x = counts[i]
            alone = x - t if x >= t else min(x, t - x)
            here = one_back + alone
            if i > 0 and x < t:
                p = counts[i - 1]
                excess = p - t if p >= t else p
                here = min(here, two_back + max(excess, t - x))
            two_back = one_back
            one_back = here
        best = one_back if best is None else min(best, one_back)
    return best


# ---- the harness: the same in every arm --------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def letters_of(seed, n, letters):
    return "".join(chr(ord('a') + next_random(seed) % letters) for _ in range(n))


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    examples = ["acab", "wddw", "aaabc", "qqq", "zzzy", "abbccc", "aaaaaaab"]
    print(show([make_string_good(s) for s in examples]))
    seed = [3389]
    random = letters_of(seed, 20000, 26)
    same = "a" * 20000
    skewed = []
    while len(skewed) < 20000:
        k = next_random(seed) % 351
        letter = 0
        while (letter + 1) * (letter + 2) // 2 <= k:
            letter += 1
        skewed.append(chr(ord('a') + letter))
    print(show([make_string_good(random), make_string_good(same), make_string_good("".join(skewed))]))
    total = 0
    check = 0
    for _ in range(2000):
        n = 3 + next_random(seed) % 18
        letters = 1 + next_random(seed) % 6
        got = make_string_good(letters_of(seed, n, letters))
        total += got
        check = (check * 31 + got) % 1000000007
    print(f"2000 random strings: sum {total}, checksum {check}")


main()
