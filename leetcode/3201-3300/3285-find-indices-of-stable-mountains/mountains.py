# LeetCode #3285 -- mirror of mountains.kara: keep each i from 1 on whose
# left neighbour is higher than the threshold.


def stable_mountains(height, threshold):
    return [i for i in range(1, len(height)) if height[i - 1] > threshold]


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def fold(v):
    h = 0
    for x in v:
        h = (h * 31 + x + 1) % 1000000007
    return h


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    global seed
    cases = [([1, 2, 3, 4, 5], 2), ([10, 1, 10, 1, 10], 3), ([10, 1, 10, 1, 10], 10), ([7, 7], 6), ([5, 6, 7, 8], 1)]
    for height, threshold in cases:
        print(show(stable_mountains(height, threshold)))
    seed = 3285
    count = 0
    check = 0
    for _ in range(2000):
        n = 2 + next_random() % 99
        height = [1 + next_random() % 100 for _ in range(n)]
        threshold = 1 + next_random() % 100
        stable = stable_mountains(height, threshold)
        count += len(stable)
        check = (check * 31 + fold(stable)) % 1000000007
    print(f"2000 random ranges: {count} stable mountains, checksum {check}")


main()
