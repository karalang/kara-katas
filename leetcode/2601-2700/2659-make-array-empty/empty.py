# LeetCode #2659: Make Array Empty -- Python mirror of the ★ arm. The
# numbers leave in increasing order. Every one costs its own removal, n
# in all; and when the next smallest sits before the one just removed,
# the front has to travel round past every number still there, n - i of
# them when i have gone.


def count_operations_to_empty_array(nums):
    n = len(nums)
    order = sorted(range(n), key=lambda i: nums[i])
    ops = n
    for i in range(1, n):
        if order[i] < order[i - 1]:
            ops += n - i
    return ops


seed = 2659


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def distinct(n):
    p = list(range(2 * n))
    for i in range(2 * n - 1, 0, -1):
        j = (next_random() * 32768 + next_random()) % (i + 1)
        p[i], p[j] = p[j], p[i]
    return [3 * x - n for x in p[:n]]


def show(v):
    return "[" + ", ".join(str(x) for x in v) + "]"


def main():
    fixed = [[3, 4, -1], [1, 2, 4, 3], [1, 2, 3], [5], [3, 2, 1], [2, 3, 4, 5, 1]]
    for nums in fixed:
        print(f"{show(nums)} -> {count_operations_to_empty_array(nums)}")
    for count, most in [(2000, 10), (3, 2000)]:
        total = 0
        check = 0
        for _ in range(count):
            n = most if count == 3 else next_random() % most + 1
            nums = distinct(n)
            answer = count_operations_to_empty_array(nums)
            total += answer
            check = (check * 1009 + answer) % 1000000007
        print(f"{count} arrays of up to {most} numbers: total {total}, checksum {check}")


if __name__ == "__main__":
    main()
