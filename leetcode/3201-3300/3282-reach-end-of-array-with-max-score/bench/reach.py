# LeetCode #3282 -- the bench, in Python, the same as reach.kara: the
# score is the sum, over the first n - 1 places, of the largest value so
# far.


def find_maximum_score(nums):
    best = 0
    score = 0
    for x in nums[: len(nums) - 1]:
        best = max(best, x)
        score += best
    return score


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    # 60 arrays of 100000 values from 1 to 10^5, the constraints' most,
    # all drawn before any is answered; each answered 5 times, from
    # index 0, 1, 2, 3 and 4 on
    seed = [3282]
    arrays = []
    for _ in range(60):
        nums = []
        for _ in range(100000):
            a = next_random(seed)
            nums.append(1 + (a * 32768 + next_random(seed)) % 100000)
        arrays.append(nums)
    total = 0
    check = 0
    for nums in arrays:
        for skip in range(5):
            score = find_maximum_score(nums[skip:])
            total += score
            check = (check * 31 + score) % 1000000007
    print(f"60 arrays of 100000 values, 5 starts: score sum {total}, checksum {check}")


main()
