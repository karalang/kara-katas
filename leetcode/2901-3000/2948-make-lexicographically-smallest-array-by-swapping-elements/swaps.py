# LeetCode #2948: Make Lexicographically Smallest Array by Swapping
# Elements -- mirror of swaps.kara (★): the numbers sorted with their
# places, cut into runs wherever neighbours differ by more than `limit`,
# each run's places sorted taking its numbers in rising order.


def lexicographically_smallest_array(nums, limit):
    n = len(nums)
    order = sorted((nums[i], i) for i in range(n))
    answer = [0] * n
    start = 0
    while start < n:
        end = start + 1
        while end < n and order[end][0] - order[end - 1][0] <= limit:
            end += 1
        places = sorted(p[1] for p in order[start:end])
        for t in range(len(places)):
            answer[places[t]] = order[start + t][0]
        start = end
    return answer


seed = 2948


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def fold(answer):
    h = len(answer)
    for x in answer:
        h = (h * 31 + x) % 1000000007
    return h


def fmt(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    print(f"{fmt(lexicographically_smallest_array([1, 5, 3, 9, 8], 2))} {fmt(lexicographically_smallest_array([1, 7, 6, 18, 2, 1], 3))} {fmt(lexicographically_smallest_array([1, 7, 28, 19, 10], 3))}")
    big = []
    for _ in range(100000):
        a = next_random()
        big.append(1 + (a * 32768 + next_random()) % 1000000000)
    print(f"{fold(lexicographically_smallest_array(big, 10000))} {fold(lexicographically_smallest_array(big, 1000000000))}")
    check = 0
    moved = 0
    for _ in range(2000):
        n = 1 + next_random() % 300
        top = [10, 1000, 1000000000][next_random() % 3]
        nums = []
        for _ in range(n):
            a = next_random()
            nums.append(1 + (a * 32768 + next_random()) % top)
        a = next_random()
        limit = (a * 32768 + next_random()) % (1 + 3 * top // n)
        answer = lexicographically_smallest_array(nums, limit)
        moved += sum(1 for i in range(n) if answer[i] != nums[i])
        check = (check * 31 + fold(answer)) % 1000000007
    print(f"2000 random cases: {moved} numbers moved, checksum {check}")


main()
