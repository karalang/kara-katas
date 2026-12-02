# Mirror of peaks.kara (the ★ arm) and its harness.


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


# q queries over n values: a third of them updates, the rest counts over
# a random range
def draw_queries(n, q, top, seed):
    queries = []
    for _ in range(q):
        if next_random(seed) % 3 == 0:
            i = next_random(seed) % n
            queries.append([2, i, 1 + next_random(seed) % top])
        else:
            a = next_random(seed) % n
            b = next_random(seed) % n
            queries.append([1, min(a, b), max(a, b)])
    return queries


def fold(answers, check):
    c = check
    for a in answers:
        c = (c * 31 + a + 1) % 1000000007
    return c


def main():
    examples = [
        ([3, 1, 4, 2, 5], [[2, 3, 4], [1, 0, 4]]),
        ([4, 1, 4, 2, 1, 5], [[2, 2, 4], [1, 0, 2], [1, 0, 4]]),
        ([1, 3, 1, 3, 1, 3, 1], [[1, 0, 6], [2, 3, 1], [1, 0, 6], [1, 2, 4], [2, 2, 5], [1, 0, 6]]),
    ]
    for nums, queries in examples:
        print("[" + ", ".join(str(a) for a in count_of_peaks(nums, queries)) + "]")
    seed = [3187]
    nums = []
    for _ in range(100000):
        r = next_random(seed) * 32768
        r += next_random(seed)
        nums.append(1 + r % 100000)
    queries = draw_queries(100000, 100000, 100000, seed)
    answers = count_of_peaks(nums, queries)
    print(f"{len(answers)} counts, sum {sum(answers)}, checksum {fold(answers, 0)}")
    total = 0
    check = 0
    for _ in range(3000):
        n = 3 + next_random(seed) % 13
        nums = [1 + next_random(seed) % 5 for _ in range(n)]
        q = 1 + next_random(seed) % 12
        queries = draw_queries(n, q, 5, seed)
        answers = count_of_peaks(nums, queries)
        total += sum(answers)
        check = fold(answers, check)
    print(f"3000 random arrays: count sum {total}, checksum {check}")


main()
