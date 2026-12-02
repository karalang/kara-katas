# Mirror of peaks.kara (the ★ arm) and its bench.


class Fenwick:
    def __init__(self, n):
        self.tree = [0] * (n + 1)

    def add(self, i, delta):
        k = i + 1
        while k < len(self.tree):
            self.tree[k] += delta
            k += k & -k

    # the sum of the flags at 0 .. i - 1
    def prefix(self, i):
        k = i
        total = 0
        while k > 0:
            total += self.tree[k]
            k -= k & -k
        return total


def is_peak(nums, i):
    return 1 if 0 < i < len(nums) - 1 and nums[i] > nums[i - 1] and nums[i] > nums[i + 1] else 0


def count_of_peaks(nums, queries):
    nums = list(nums)
    n = len(nums)
    flags = Fenwick(n)
    for i in range(n):
        flags.add(i, is_peak(nums, i))
    answers = []
    for query in queries:
        if query[0] == 1:
            l, r = query[1], query[2]
            answers.append(0 if r - l < 2 else flags.prefix(r) - flags.prefix(l + 1))
        else:
            i = query[1]
            for j in range(max(i - 1, 0), min(i + 1, n - 1) + 1):
                flags.add(j, -is_peak(nums, j))
            nums[i] = query[2]
            for j in range(max(i - 1, 0), min(i + 1, n - 1) + 1):
                flags.add(j, is_peak(nums, j))
    return answers


def next_random(state):
    state[0] = (state[0] * 1103515245 + 12345) % 2147483648
    return state[0] // 65536


def main():
    seed = [3187]
    cases = []
    for _ in range(4):
        nums = []
        for _ in range(100000):
            r = next_random(seed) * 32768
            r += next_random(seed)
            nums.append(1 + r % 100000)
        queries = []
        for _ in range(100000):
            if next_random(seed) % 3 == 0:
                i = next_random(seed) % 100000
                queries.append([2, i, 1 + next_random(seed) % 100000])
            else:
                a = next_random(seed) % 100000
                b = next_random(seed) % 100000
                queries.append([1, min(a, b), max(a, b)])
        cases.append((nums, queries))
    total = 0
    check = 0
    for _ in range(3):
        for nums, queries in cases:
            for a in count_of_peaks(nums, queries):
                total += a
                check = (check * 31 + a + 1) % 1000000007
    print(f"4 arrays of 100000 values and 100000 queries, 3 rounds: count sum {total}, checksum {check}")


main()
