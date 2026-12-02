"""LeetCode #2610: Convert an Array Into a 2D Array With Conditions -- the
★ arm in Python, benched: the k-th copy of a number goes in row k - 1,
and the same workload as convert.kara."""


def find_matrix(nums):
    copies = [0] * (len(nums) + 1)
    rows = []
    for x in nums:
        row = copies[x]
        if row == len(rows):
            rows.append([])
        rows[row].append(x)
        copies[x] += 1
    return rows


def main():
    seed = 2610

    def next_random():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    n = 100000
    nums = [next_random() % 1000 + 1 for _ in range(n)]
    check = 0
    for p in range(100):
        for _ in range(10):
            hi = next_random()
            i = (hi * 32768 + next_random()) % n
            nums[i] = next_random() % 1000 + 1
        rows = find_matrix(nums)
        check = (check * 31 + len(rows) + p) % 1000000007
        for row in rows:
            check = (check * 31 + len(row) * 1001 + row[0]) % 1000000007
    print(f"100 passes over 100000 numbers: checksum {check}")


if __name__ == "__main__":
    main()
