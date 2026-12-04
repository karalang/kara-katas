# LeetCode #3318 -- the bench, in Python, the same as xsum.kara: each window on its own,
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


def main():
    # 50000 arrays of 50 numbers, the constraints' most, each from 1 to a
    # top drawn from 1 to 50, with k from 1 to 50 and x from 1 to k, all
    # drawn before any is answered
    seed = [3318]
    cases = []
    for _ in range(50000):
        top = 1 + next_random(seed) % 50
        nums = [1 + next_random(seed) % top for _ in range(50)]
        k = 1 + next_random(seed) % 50
        x = 1 + next_random(seed) % k
        cases.append((nums, k, x))
    total = 0
    check = 0
    for nums, k, x in cases:
        for s in find_x_sum(nums, k, x):
            total += s
            check = (check * 31 + s) % 1000000007
    print(f"{len(cases)} arrays of 50 numbers: sum {total}, checksum {check}")


main()
