# LeetCode #1389: Create Target Array in the Given Order -- Python mirror
# of the ★ arm: each value put in at its index with `list.insert`, which
# moves the values after it up one.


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


def fold(target):
    h = 0
    for v in target:
        h = (h * 131 + v + 1) % 1000000007
    return h


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    print(show(create_target_array([0, 1, 2, 3, 4], [0, 1, 2, 2, 1])))
    print(show(create_target_array([1, 2, 3, 4, 0], [0, 1, 2, 3, 0])))
    print(show(create_target_array([1], [0])))
    nums = [i * 37 % 101 for i in range(100)]
    first = [0] * 100
    last = list(range(100))
    middle = [i // 2 for i in range(100)]
    a = fold(create_target_array(nums, first))
    b = fold(create_target_array(nums, last))
    c = fold(create_target_array(nums, middle))
    print(f"100 values: first {a}, last {b}, middle {c}")
    check = 0
    for _ in range(2000):
        n = 1 + next_random() % 100
        nums = []
        index = []
        for i in range(n):
            nums.append(next_random() % 101)
            index.append(next_random() % (i + 1))
        check = (check * 131 + fold(create_target_array(nums, index))) % 1000000007
    print(f"2000 random orders: checksum {check}")


main()
