# LeetCode #2679: Sum in a Matrix -- the mirror of matrix.kara. Each row
# sorted; the j-th largest numbers of the rows are the ones removed
# together at step j, and the largest of each such column is added.


def matrix_sum(nums):
    rows = [sorted(r) for r in nums]
    score = 0
    for c in range(len(rows[0])):
        score += max(r[c] for r in rows)
    return score


seed = 2679


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def show(m):
    return "[" + ", ".join("[" + ", ".join(str(x) for x in r) + "]" for r in m) + "]"


def main():
    fixed = [
        [[7, 2, 1], [6, 4, 2], [6, 5, 3], [3, 2, 1]],
        [[1]],
        [[3, 1, 2]],
        [[4], [9], [2]],
        [[5, 5], [5, 5]],
        [[0, 0, 7], [8, 0, 0], [0, 9, 0]],
    ]
    for nums in fixed:
        print(f"{show(nums)} -> {matrix_sum(nums)}")
    for count, most_rows, most_cols, top in [(2000, 6, 6, 20), (3, 100, 200, 1000)]:
        total = check = 0
        for _ in range(count):
            m = most_rows if count == 3 else next_random() % most_rows + 1
            n = most_cols if count == 3 else next_random() % most_cols + 1
            nums = [[next_random() % (top + 1) for _ in range(n)] for _ in range(m)]
            a = matrix_sum(nums)
            total += a
            check = (check * 1009 + a + 1) % 1000000007
        print(f"{count} matrices of up to {most_rows} by {most_cols}: total {total}, checksum {check}")


main()
