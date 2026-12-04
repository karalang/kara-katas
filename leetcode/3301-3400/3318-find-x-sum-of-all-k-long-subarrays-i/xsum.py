# LeetCode #3318 -- Python mirror of xsum.kara: each window on its own,
# a count for each value from 1 to 50, the values that occur sorted by
# count and then by value, both falling, and the first x of them summed
# as value times count.


def find_x_sum(nums, k, x):
    sums = []
    for start in range(len(nums) - k + 1):
        count = [0] * 51
        for i in range(start, start + k):
            count[nums[i]] += 1
        present = sorted(((count[v], v) for v in range(1, 51) if count[v] > 0), reverse=True)
        sums.append(sum(c * v for c, v in present[:x]))
    return sums


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    examples = [
        ([1, 1, 2, 2, 3, 4, 2, 3], 6, 2),
        ([3, 8, 7, 8, 7, 5], 2, 2),
        ([5, 1, 4, 2], 3, 3),
        ([1, 2, 3, 4, 5, 6], 4, 2),
    ]
    for nums, k, x in examples:
        print(show(find_x_sum(nums, k, x)))
    seed = [3318]
    lines = []
    for top, k, x in [(1, 50, 1), (50, 25, 5), (3, 10, 2)]:
        nums = [50 if top == 1 else 1 + next_random(seed) % top for _ in range(50)]
        answer = find_x_sum(nums, k, x)
        lines.append(f"{len(answer)} windows, sum {sum(answer)}")
    print("; ".join(lines))
    check = 0
    total = 0
    for _ in range(2000):
        n = 1 + next_random(seed) % 50
        top = 1 + next_random(seed) % 50
        nums = [1 + next_random(seed) % top for _ in range(n)]
        k = 1 + next_random(seed) % n
        x = 1 + next_random(seed) % k
        for s in find_x_sum(nums, k, x):
            total += s
            check = (check * 31 + s) % 1000000007
        check = (check * 31 + n) % 1000000007
    print(f"2000 random arrays: sum {total}, checksum {check}")


main()
