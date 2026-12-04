# LeetCode #1389 bench -- Python: the ★ arm: each value put in at its
# index with `list.insert`, which moves the values after it up one.


def create_target_array(nums, index):
    target = []
    for i in range(len(nums)):
        target.insert(index[i], nums[i])
    return target


seed = 1389


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    global seed
    n = 100
    nums = []
    index = []
    for i in range(n):
        nums.append(next_random() % 101)
        index.append(next_random() % (i + 1))
    check = 0
    for _ in range(400000):
        seed = (seed + check) % 2147483648
        i = next_random() % n
        nums[i] = next_random() % 101
        index[i] = next_random() % (i + 1)
        target = create_target_array(nums, index)
        check = (check * 131 + target[i] + 7 * target[n - 1 - i]) % 1000000007
    print(f"400000 rounds over 100 values: checksum {check}")


main()
