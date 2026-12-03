# LeetCode #3285 -- the bench, in Python, the same as mountains.kara:
# keep each i from 1 on whose left neighbour is higher than the
# threshold.


def stable_mountains(height, threshold):
    return [i for i in range(1, len(height)) if height[i - 1] > threshold]


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    # 12000 ranges of 100 mountains from 1 to 100, the constraints' most,
    # all drawn before any is answered; each asked with every threshold
    # from 1 to 100
    seed = [3285]
    ranges = [[1 + next_random(seed) % 100 for _ in range(100)] for _ in range(12000)]
    count = 0
    check = 0
    for height in ranges:
        for threshold in range(1, 101):
            stable = stable_mountains(height, threshold)
            count += len(stable)
            if stable:
                check = (check * 31 + stable[-1]) % 1000000007
    print(f"12000 ranges, 100 thresholds: {count} stable mountains, checksum {check}")


main()
