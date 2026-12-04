# LeetCode #3351 -- the ★ arm in Python: count and total of the good
# subsequences ending in each value, a value v at index v + 1; x adds
# c = count[x - 1] + count[x + 1] + 1 of them, summing to total[x - 1] +
# total[x + 1] + x * c.
MOD = 1000000007


def sum_of_good_subsequences(nums):
    top = max(nums)
    count = [0] * (top + 3)
    total = [0] * (top + 3)
    for x in nums:
        at = x + 1
        c = (count[at - 1] + count[at + 1] + 1) % MOD
        s = (total[at - 1] + total[at + 1] + x * c) % MOD
        count[at] = (count[at] + c) % MOD
        total[at] = (total[at] + s) % MOD
    return sum(total) % MOD


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def show(values):
    return "[" + ", ".join(str(v) for v in values) + "]"


def main():
    examples = [[1, 2, 1], [3, 4, 5], [7], [0, 1], [5, 5], [1, 2, 3, 2, 1]]
    print(show([sum_of_good_subsequences(x) for x in examples]))
    seed = [3351]
    turns = [1 + i % 2 for i in range(100000)]
    walk = [50000]
    for i in range(1, 100000):
        step = 1 if next_random(seed) % 2 == 0 else -1
        walk.append(max(0, min(100000, walk[i - 1] + step)))
    scattered = []
    for _ in range(100000):
        a = next_random(seed)
        b = next_random(seed)
        scattered.append((a * 32768 + b) % 100001)
    flat = [100000] * 100000
    print(show([sum_of_good_subsequences(x) for x in (turns, walk, scattered, flat)]))
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random(seed) % 60
        top = next_random(seed) % 21
        nums = [next_random(seed) % (top + 1) for _ in range(n)]
        s = sum_of_good_subsequences(nums)
        total += s
        check = (check * 31 + s) % 1000000007
    print(f"2000 random arrays: sum {total}, checksum {check}")


main()
