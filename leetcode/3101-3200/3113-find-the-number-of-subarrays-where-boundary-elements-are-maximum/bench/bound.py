# LeetCode #3113 bench -- the ★ arm's mirror: a strictly falling stack of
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
    count, n = 20, 500000
    # values from 1 to 1000, so equal values meet often
    cases = [[1 + next_random() % 1000 for _ in range(n)] for _ in range(count)]
    check = 0
    for nums in cases:
        check = (check * 31 + number_of_subarrays(nums)) % 1000000007
    print(f"{count} arrays of {n} values: checksum {check}")


main()
