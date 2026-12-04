# LeetCode #3350 -- the ★ arm in Python: the run so far and the run
# before it, each run offering run // 2 and min(previous, run).


def max_increasing_subarrays(nums):
    best = 0
    previous = 0
    current = 1
    for i in range(1, len(nums)):
        if nums[i] > nums[i - 1]:
            current += 1
        else:
            previous = current
            current = 1
        best = max(best, max(current // 2, min(previous, current)))
    return best


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def random_walk(seed, n, fall):
    a = next_random(seed)
    b = next_random(seed)
    nums = [(a * 32768 + b) % 2000000001 - 1000000000]
    for i in range(1, n):
        if next_random(seed) % fall == 0:
            step = -(next_random(seed) % 50)
        else:
            step = 1 + next_random(seed) % 50
        nums.append(nums[i - 1] + step)
    return nums


def show(values):
    return "[" + ", ".join(str(v) for v in values) + "]"


def main():
    examples = [
        [2, 5, 7, 8, 9, 2, 3, 4, 3, 1],
        [1, 2, 3, 4, 4, 4, 4, 5, 6, 7],
        [-5, 5],
        [5, -5],
        [1, 2, 3, 4, 5, 6, 7],
        [1, 2, 3, 0, 1, 2, 3, 4],
    ]
    print(show([max_increasing_subarrays(x) for x in examples]))
    seed = [3350]
    rising = [i * 10000 - 1000000000 for i in range(200000)]
    falling = rising[::-1]
    zigzag = [i % 2 for i in range(200000)]
    big = [
        max_increasing_subarrays(rising),
        max_increasing_subarrays(falling),
        max_increasing_subarrays(zigzag),
        max_increasing_subarrays(random_walk(seed, 200000, 100)),
        max_increasing_subarrays(random_walk(seed, 200000, 5000)),
    ]
    print(show(big))
    total = 0
    check = 0
    for _ in range(2000):
        n = 2 + next_random(seed) % 299
        fall = 1 + next_random(seed) % 30
        k = max_increasing_subarrays(random_walk(seed, n, fall))
        total += k
        check = (check * 31 + k) % 1000000007
    print(f"2000 random walks: sum {total}, checksum {check}")


main()
