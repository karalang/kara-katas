# LeetCode #3388 -- mirrors bench/splits.kara: both conditions read from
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



# ---- the bench --------------------------------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    # 5000 values, the constraints' most, from 0 to 2, drawn once; then
    # 2 rounds, the r-th setting one value anew and counting again
    seed = [3388]
    n = 5000
    nums = [next_random(seed) % 3 for _ in range(n)]
    total = 0
    check = 0
    for r in range(2):
        nums[r * 7919 % n] = next_random(seed) % 3
        got = beautiful_splits(nums)
        total += got
        check = (check * 31 + got) % 1000000007
    print(f"2 rounds over 5000 values: sum {total}, checksum {check}")


main()
