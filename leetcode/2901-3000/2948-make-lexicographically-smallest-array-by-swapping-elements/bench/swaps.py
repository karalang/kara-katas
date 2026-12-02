# LeetCode #2948: Make Lexicographically Smallest Array by Swapping
# Elements -- bench mirror of swaps.kara (★): the numbers sorted with
# their places, cut into runs, each run's places sorted.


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


def main():
    count = 20
    rounds = 3
    cases = []
    for _ in range(count):
        nums = []
        for _ in range(100000):
            a = next_random()
            nums.append(1 + (a * 32768 + next_random()) % 1000000000)
        cases.append(nums)
    check = 0
    for rnd in range(rounds):
        for nums in cases:
            for x in lexicographically_smallest_array(nums, 20000):
                check = (check * 31 + x + rnd) % 1000000007
    print(f"{count} arrays of 100000 numbers, {rounds} rounds: checksum {check}")


main()
