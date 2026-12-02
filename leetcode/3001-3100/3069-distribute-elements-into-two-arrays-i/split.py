# LeetCode #3069 -- the ★ arm's mirror: two lists, each later value
# appended to the one whose last value is larger.


def result_array(nums):
    arr1 = [nums[0]]
    arr2 = [nums[1]]
    for v in nums[2:]:
        if arr1[-1] > arr2[-1]:
            arr1.append(v)
        else:
            arr2.append(v)
    return arr1 + arr2


seed = 3069


def nr():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def distinct_values(n):
    pool = list(range(1, 101))
    for i in range(99, 0, -1):
        j = nr() % (i + 1)
        pool[i], pool[j] = pool[j], pool[i]
    return pool[:n]


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    print(f"{show(result_array([2, 1, 3]))} {show(result_array([5, 4, 3, 8]))}")
    rising = list(range(1, 51))
    falling = rising[::-1]
    shuffled = distinct_values(50)
    print(show(result_array(rising)))
    print(show(result_array(falling)))
    print(show(result_array(shuffled)))
    check = 0
    first_side = 0
    for _ in range(20000):
        n = 3 + nr() % 48
        nums = distinct_values(n)
        result = result_array(nums)
        for i, v in enumerate(result):
            check = (check * 31 + v * (i + 1)) % 1000000007
        first_side += result.index(nums[1])
    print(f"20000 random arrays: arr1 lengths {first_side}, checksum {check}")


main()
