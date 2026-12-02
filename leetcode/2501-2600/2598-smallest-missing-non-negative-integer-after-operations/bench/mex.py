# LeetCode #2598: Smallest Missing Non-negative Integer After Operations
# -- the ★ arm in Python, benched: the same walk and the same workload as
# mex.kara.

def find_smallest_integer(nums, value):
    count = [0] * value
    for x in nums:
        count[x % value] += 1
    m = 0
    while count[m % value] > 0:
        count[m % value] -= 1
        m += 1
    return m


seed = 2598


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def wide():
    hi = next_random()
    lo = next_random()
    return hi * 32768 + lo


def main():
    nums = [wide() % 2000000001 - 1000000000 for _ in range(100000)]
    check = 0
    for pass_ in range(1500):
        for _ in range(100):
            i = wide() % 100000
            nums[i] = wide() % 2000000001 - 1000000000
        value = next_random() % 1000 + 1
        check = (check * 31 + find_smallest_integer(nums, value) + pass_) % 1000000007
    print(f"1500 passes over 100000 numbers: checksum {check}")


main()
