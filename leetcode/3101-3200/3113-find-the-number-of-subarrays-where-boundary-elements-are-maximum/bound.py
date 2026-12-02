# LeetCode #3113 -- the ★ arm's mirror: a strictly falling stack of
# (value, copies); each value pops the smaller ones, joins an equal top
# or starts its own entry, and ends as many subarrays as the top's
# copies.


def number_of_subarrays(nums):
    stack = []
    count = 0
    for x in nums:
        while stack and stack[-1][0] < x:
            stack.pop()
        if stack and stack[-1][0] == x:
            stack[-1][1] += 1
        else:
            stack.append([x, 1])
        count += stack[-1][1]
    return count


seed = 3113


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def main():
    print(f"{number_of_subarrays([1, 4, 3, 3, 2])} {number_of_subarrays([3, 3, 3])} {number_of_subarrays([1])}")
    wide = []
    for _ in range(100000):
        high = next_random()
        low = next_random()
        wide.append(1 + (high * 32768 + low) % 1000000000)
    few = [1 + next_random() % 3 for _ in range(3000)]
    print(f"{number_of_subarrays(wide)} {number_of_subarrays(few)}")
    total = 0
    check = 0
    for _ in range(20000):
        n = 1 + next_random() % 30
        nums = [1 + next_random() % 6 for _ in range(n)]
        count = number_of_subarrays(nums)
        total += count
        check = (check * 31 + count) % 1000000007
    print(f"20000 random arrays: subarray sum {total}, checksum {check}")


main()
