# LeetCode #1929: Concatenation of Array -- bench: the ★ arm over 20 lists of
# 1000 numbers built once, 1000000 calls


def get_concatenation(nums):
    ans = list(nums)
    ans.extend(nums)
    return ans


seed = [1929]


def next_random():
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    lists = [[1 + next_random() % 1000 for _ in range(1000)] for _ in range(20)]
    check = 0
    for i in range(1000000):
        ans = get_concatenation(lists[(check + i) % 20])
        check = (check * 31 + ans[(check + 7 * i) % 2000]) % 1000000007
    print(f"1000000 calls: checksum {check}")


main()
