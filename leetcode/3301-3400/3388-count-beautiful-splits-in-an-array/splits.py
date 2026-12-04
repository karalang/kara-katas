# LeetCode #3388 -- mirrors splits.kara: both conditions read from
# Z-arrays, one for the whole array and one for each suffix nums[i..].


def z_array(s):
    n = len(s)
    z = [0] * n
    if n == 0:
        return z
    z[0] = n
    left, right = 0, 0
    for k in range(1, n):
        if k < right:
            z[k] = min(right - k, z[k - left])
        while k + z[k] < n and s[z[k]] == s[k + z[k]]:
            z[k] += 1
        if k + z[k] > right:
            left = k
            right = k + z[k]
    return z


def beautiful_splits(nums):
    n = len(nums)
    whole = z_array(nums)
    count = 0
    for i in range(1, n):
        rest = z_array(nums[i:])
        for j in range(i + 1, n):
            length = j - i
            if (length >= i and whole[i] >= i) or (n - j >= length and rest[length] >= length):
                count += 1
    return count


# ---- the harness: the same in every arm --------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    examples = [[1, 1, 2, 1], [1, 2, 3, 4], [7, 7], [0, 0, 0, 0, 0, 0], [1, 2, 1, 2, 1, 2]]
    print(show([beautiful_splits(v) for v in examples]))
    seed = [3388]
    zeros = [0] * 5000
    random = [next_random(seed) % 51 for _ in range(5000)]
    thirds = [i % 3 for i in range(5000)]
    print(show([beautiful_splits(zeros), beautiful_splits(random), beautiful_splits(thirds)]))
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random(seed) % 30
        top = next_random(seed) % 4
        nums = [next_random(seed) % (top + 1) for _ in range(n)]
        got = beautiful_splits(nums)
        total += got
        check = (check * 31 + got) % 1000000007
    print(f"2000 random arrays: sum {total}, checksum {check}")


main()
