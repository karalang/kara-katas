# LeetCode #3069 -- the bench twin of split.kara.


def result_array(nums):
    arr1 = [nums[0]]
    arr2 = [nums[1]]
    for v in nums[2:]:
        if arr1[-1] > arr2[-1]:
            arr1.append(v)
        else:
            arr2.append(v)
    arr1.extend(arr2)
    return arr1


seed = 3069


def nr():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    count, size, rounds = 20000, 50, 40
    cases = []
    for _ in range(count):
        pool = list(range(1, 101))
        for i in range(99, 0, -1):
            j = nr() % (i + 1)
            pool[i], pool[j] = pool[j], pool[i]
        cases.append(pool[:size])
    check = 0
    for rnd in range(rounds):
        for nums in cases:
            result = result_array(nums)
            check = (check * 31 + result[rnd] * 100 + result[size - 1 - rnd]) % 1000000007
    print(f"{count} arrays of {size} values, {rounds} rounds: checksum {check}")


main()
