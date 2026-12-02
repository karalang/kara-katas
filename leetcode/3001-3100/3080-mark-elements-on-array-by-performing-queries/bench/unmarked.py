# LeetCode #3080 bench -- the ★ arm: the places sorted by (value,
# place), and a cursor through that order skipping places marked.


def unmarked_sum_array(nums, queries):
    n = len(nums)
    order = sorted(range(n), key=lambda i: (nums[i], i))
    marked = [False] * n
    left = sum(nums)
    cursor = 0
    answer = []
    for index, k in queries:
        if not marked[index]:
            marked[index] = True
            left -= nums[index]
        more = k
        while more > 0 and cursor < n:
            i = order[cursor]
            cursor += 1
            if not marked[i]:
                marked[i] = True
                left -= nums[i]
                more -= 1
        answer.append(left)
    return answer


def main():
    count, size, rounds = 10, 100000, 2
    seed = 3080

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    cases = []
    for _ in range(count):
        nums = []
        for _ in range(size):
            hi = nr()
            lo = nr()
            nums.append(1 + (hi * 32768 + lo) % 100000)
        queries = []
        for _ in range(size):
            hi = nr()
            lo = nr()
            queries.append([(hi * 32768 + lo) % size, nr() % 3])
        cases.append((nums, queries))
    check = 0
    for rnd in range(rounds):
        for nums, queries in cases:
            for a in unmarked_sum_array(nums, queries):
                check = (check * 31 + a + rnd) % 1000000007
    print(f"{count} cases of {size} values and queries, {rounds} rounds: checksum {check}")


main()
