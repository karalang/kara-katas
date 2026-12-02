"""LeetCode #2640: Find the Score of All Prefixes of an Array -- the ★ arm
in Python, benched: one walk keeping the largest number so far and the
score so far, and the same workload as score.kara."""


def find_prefix_score(nums):
    answer = []
    largest = 0
    score = 0
    for x in nums:
        if x > largest:
            largest = x
        score += x + largest
        answer.append(score)
    return answer


def main():
    seed = 2640

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    def wide():
        hi = next_random()
        return hi * 32768 + next_random()

    n = 100000
    nums = [wide() % 1000000 + 1 for _ in range(n)]
    check = 0
    for pass_ in range(3000):
        for _ in range(100):
            at = wide() % n
            nums[at] = wide() % 1000000 + 1
        total = sum(find_prefix_score(nums))
        check = (check * 31 + total % 1000000007 + pass_) % 1000000007
    print(f"3000 passes over 100000 numbers: checksum {check}")


if __name__ == "__main__":
    main()
