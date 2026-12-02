# LeetCode #2574: Left and Right Sum Differences -- the ★ arm's one walk
# against the total, benched; mirrors diff.kara.

MOD = 1000000007


def left_right_difference(nums):
    total = sum(nums)
    left = 0
    answer = []
    for x in nums:
        right = total - left - x
        answer.append(abs(left - right))
        left += x
    return answer


seed = 2574


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    arrays = [[next_random() % 30000 + 1 for _ in range(2000)] for _ in range(100)]
    count = len(arrays)
    check = 0
    for p in range(300):
        for a in range(count):
            at = next_random() % 2000
            arrays[a][at] = next_random() % 30000 + 1
        start = check % count
        for i in range(count):
            answer = left_right_difference(arrays[(start + i) % count])
            check = (check * 31 + sum(answer) % MOD + p) % MOD
    print(f"300 passes over 100 arrays of 2000 numbers: checksum {check}")


main()
