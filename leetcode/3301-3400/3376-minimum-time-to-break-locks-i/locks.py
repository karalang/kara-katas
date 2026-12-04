# LeetCode #3376 -- the Python mirror of the ★ arm: breaking a lock of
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


# ---- the harness: the same in every arm --------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    examples = [([3, 4, 1], 1), ([2, 5, 4], 2), ([7], 3), ([5, 5, 5, 5], 1), ([1, 100, 10, 1000], 10)]
    print(show([find_minimum_time(s, k) for s, k in examples]))
    seed = [3376]
    strong = [1000000] * 8
    random = []
    for _ in range(8):
        a = next_random(seed)
        b = next_random(seed)
        random.append(1 + (a * 32768 + b) % 1000000)
    small = list(range(1, 9))
    print(show([find_minimum_time(strong, 1), find_minimum_time(random, 10), find_minimum_time(small, 1)]))
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random(seed) % 8
        top = 1 + next_random(seed) % 100
        strength = [1 + next_random(seed) % top for _ in range(n)]
        k = 1 + next_random(seed) % 10
        got = find_minimum_time(strength, k)
        total += got
        check = (check * 31 + got) % 1000000007
    print(f"2000 random arrays: sum {total}, checksum {check}")


main()
