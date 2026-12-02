"""LeetCode #2610: Convert an Array Into a 2D Array With Conditions -- the
Python mirror of the ★ arm: the k-th copy of a number goes in row k - 1."""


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


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def sorted_rows(rows):
    return [sorted(row) for row in rows]


def valid(nums, rows):
    copies = [0] * (len(nums) + 1)
    for x in nums:
        copies[x] += 1
    used = [0] * (len(nums) + 1)
    for row in rows:
        if len(set(row)) != len(row) or any(x < 1 or x > len(nums) for x in row):
            return False
        for x in row:
            used[x] += 1
    return len(rows) == max(copies) and used == copies


def show(v):
    if isinstance(v, list):
        return "[" + ", ".join(show(x) for x in v) + "]"
    return str(v)


def main():
    fixed = [
        [1, 3, 4, 1, 2, 3, 1],
        [1, 2, 3, 4],
        [1],
        [2, 2, 2, 2],
        [3, 1, 2, 3, 1, 2],
        [5, 4, 5, 3, 4, 5, 2, 3, 4, 5, 1, 2, 3, 4, 5],
    ]
    for nums in fixed:
        rows = find_matrix(nums)
        print(f"{show(nums)} -> {show(sorted_rows(rows))}, valid {str(valid(nums, rows)).lower()}")
    seed = [2610]
    for count, most in [(2000, 12), (3, 200)]:
        total = 0
        check = 0
        wrong = 0
        for _ in range(count):
            n = most if count == 3 else next_random(seed) % most + 1
            nums = [next_random(seed) % n + 1 for _ in range(n)]
            answer = find_matrix(nums)
            if not valid(nums, answer):
                wrong += 1
            rows = sorted_rows(answer)
            total += len(rows)
            for row in rows:
                for x in row:
                    check = (check * 31 + x) % 1000000007
                check = (check * 31 + 1000) % 1000000007
        print(f"{count} arrays of up to {most} numbers: {total} rows, {wrong} not valid, checksum {check}")


if __name__ == "__main__":
    main()
