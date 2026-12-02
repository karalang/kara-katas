# LeetCode #3080 -- the ★ arm's mirror: the places sorted by (value,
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
    seed = 3080

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    first = unmarked_sum_array([1, 2, 2, 1, 2, 3, 1], [[1, 2], [3, 3], [4, 2]])
    second = unmarked_sum_array([1, 4, 2, 3], [[0, 1]])
    print(f"{first} {second}")
    n = 100000
    nums = []
    for _ in range(n):
        hi = nr()
        lo = nr()
        nums.append(1 + (hi * 32768 + lo) % 100000)
    queries = []
    for _ in range(n):
        hi = nr()
        lo = nr()
        queries.append([(hi * 32768 + lo) % n, nr() % 4])
    answers = unmarked_sum_array(nums, queries)
    check = 0
    for a in answers:
        check = (check * 31 + a) % 1000000007
    print(f"{answers[0]} {answers[999]} {answers[n - 1]}, checksum {check}")
    total = 0
    check = 0
    for _ in range(3000):
        top = [3, 20, 100000][nr() % 3]
        n = 1 + nr() % 12
        nums = [1 + nr() % top for _ in range(n)]
        m = 1 + nr() % n
        queries = []
        for _ in range(m):
            index = nr() % n
            queries.append([index, nr() % n])
        for a in unmarked_sum_array(nums, queries):
            total += a
            check = (check * 31 + a) % 1000000007
    print(f"3000 random cases: answer sum {total}, checksum {check}")


main()
