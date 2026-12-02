# LeetCode #2679: Sum in a Matrix -- benchmark. The ★ arm's sum: a copy
# of each row sorted, and the largest of each column of the sorted rows
# added. The same workload as matrix.kara.


def matrix_sum(nums):
    rows = [list(r) for r in nums]
    for row in rows:
        row.sort()
    score = 0
    for c in range(len(rows[0])):
        largest = 0
        for row in rows:
            largest = max(largest, row[c])
        score += largest
    return score


seed = 2679


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    m, n = 300, 500
    nums = [[next_random() % 1001 for _ in range(n)] for _ in range(m)]
    check = 0
    for p in range(150):
        for _ in range(1000):
            r = next_random() % m
            c = next_random() % n
            nums[r][c] = next_random() % 1001
        check = (check * 1009 + matrix_sum(nums) + p) % 1000000007
    print(f"150 passes over a 300 by 500 matrix: checksum {check}")


main()
