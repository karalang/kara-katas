# LeetCode #3389 -- mirrors bench/good.kara: every letter ends at 0 or at a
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



# ---- the bench --------------------------------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    # 2 * 10^4 letters, the constraints' most, from the first 4, drawn
    # once; then 200 rounds, the r-th setting one letter anew and
    # answering again
    seed = [3389]
    n = 20000
    letters = [chr(ord('a') + next_random(seed) % 4) for _ in range(n)]
    total = 0
    check = 0
    for r in range(200):
        letters[r * 7919 % n] = chr(ord('a') + next_random(seed) % 4)
        got = make_string_good("".join(letters))
        total += got
        check = (check * 31 + got) % 1000000007
    print(f"200 rounds over 20000 letters: sum {total}, checksum {check}")


main()
