"""LeetCode #2604: Minimum Time to Eat All Grains -- the Python mirror of
the ★ arm: binary search on the time, each test a greedy left-to-right
sweep of the sorted hens over the sorted grains."""


def every_grain_eaten(hens, grains, t):
    j = 0
    for h in hens:
        if j == len(grains):
            break
        reach = h + t
        if grains[j] < h:
            d = h - grains[j]
            if d > t:
                return False
            reach = max(h + t - 2 * d, h + (t - d) // 2)
        while j < len(grains) and grains[j] <= reach:
            j += 1
    return j == len(grains)


def minimum_time(hens, grains):
    hens = sorted(hens)
    grains = sorted(grains)
    lo = 0
    hi = abs(hens[0] - grains[0]) + grains[-1] - grains[0]
    while lo < hi:
        mid = (lo + hi) // 2
        if every_grain_eaten(hens, grains, mid):
            hi = mid
        else:
            lo = mid + 1
    return lo


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    fixed = [
        ([3, 6, 7], [2, 4, 7, 9]),
        ([4, 6, 109, 111, 213, 215], [5, 110, 214]),
        ([5], [5]),
        ([10], [8, 15]),
        ([0, 1000], [500]),
        ([0], [1000000000, 0]),
    ]
    for hens, grains in fixed:
        print(f"{show(hens)}, {show(grains)} -> {minimum_time(hens, grains)}")
    seed = [2604]
    for count, most, top in [(1000, 6, 30), (3, 150, 1000000000)]:
        total = 0
        check = 0
        for _ in range(count):
            n = 150 if most == 150 else next_random(seed) % most + 1
            m = 150 if most == 150 else next_random(seed) % most + 1
            hens = [(next_random(seed) * 32768 + next_random(seed)) % (top + 1) for _ in range(n)]
            grains = [(next_random(seed) * 32768 + next_random(seed)) % (top + 1) for _ in range(m)]
            answer = minimum_time(hens, grains)
            total += answer
            check = (check * 31 + answer) % 1000000007
        print(f"{count} cases of up to {most} hens and grains at 0 to {top}: total {total}, checksum {check}")


if __name__ == "__main__":
    main()
