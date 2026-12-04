# LeetCode #3376 -- the bench in Python, the ★ arm: breaking a lock of
# strength s with factor x takes ceil(s / x) minutes, and the factor after
# j locks is 1 + j k; a table over the subsets of locks broken, each
# holding the least time to break them.


def find_minimum_time(strength, k):
    n = len(strength)
    full = 1 << n
    best = [None] * full
    best[0] = 0
    for mask in range(full):
        if best[mask] is None:
            continue
        x = 1 + bin(mask).count("1") * k
        for i in range(n):
            if mask & (1 << i) == 0:
                nxt = mask | (1 << i)
                time = best[mask] + (strength[i] + x - 1) // x
                if best[nxt] is None or time < best[nxt]:
                    best[nxt] = time
    return best[full - 1]


# ---- the bench ---------------------------------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def strength_draw(seed):
    # two draws a strength, since a draw is less than 32768
    a = next_random(seed)
    b = next_random(seed)
    return 1 + (a * 32768 + b) % 1000000


def main():
    # 8 locks, the constraints' most, strengths up to 10^6, drawn once;
    # then 20000 rounds, the r-th drawing one strength anew and answering
    # with k = 1 + r % 10
    seed = [3376]
    strength = [strength_draw(seed) for _ in range(8)]
    total = 0
    check = 0
    for r in range(20000):
        strength[r % 8] = strength_draw(seed)
        got = find_minimum_time(strength, 1 + r % 10)
        total += got
        check = (check * 31 + got) % 1000000007
    print(f"20000 rounds over 8 locks: sum {total}, checksum {check}")


main()
