# LeetCode #3282 -- mirror of reach.kara: the score is the sum, over the
# first n - 1 places, of the largest value so far.


def find_maximum_score(nums):
    best = 0
    score = 0
    for x in nums[: len(nums) - 1]:
        best = max(best, x)
        score += best
    return score


seed = 0


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    global seed
    cases = [[1, 3, 1, 5], [4, 3, 1, 3, 2], [5], [9, 7, 5, 3, 1], [1, 2, 3, 4, 5]]
    print("[" + ", ".join(str(find_maximum_score(c)) for c in cases) + "]")
    seed = 3282
    rnd = []
    for _ in range(100000):
        a = next_random()
        rnd.append(1 + (a * 32768 + next_random()) % 100000)
    rising = list(range(1, 100001))
    falling = list(range(100000, 0, -1))
    print(f"{find_maximum_score(rnd)} {find_maximum_score(rising)} {find_maximum_score(falling)}")
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random() % 10
        nums = [1 + next_random() % 10 for _ in range(n)]
        score = find_maximum_score(nums)
        total += score
        check = (check * 31 + score) % 1000000007
    print(f"2000 random arrays: score sum {total}, checksum {check}")


main()
