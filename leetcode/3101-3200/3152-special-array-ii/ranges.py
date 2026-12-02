# LeetCode #3152 -- the ★ arm's mirror: the adjacent pairs that share a
# parity counted by prefix, and a query asks whether the count over its
# pairs is 0.


def is_array_special(nums, queries):
    n = len(nums)
    bad = [0] * n
    for i in range(1, n):
        bad[i] = bad[i - 1] + (1 if nums[i] % 2 == nums[i - 1] % 2 else 0)
    return [bad[q[1]] == bad[q[0]] for q in queries]


seed = 3152


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def draw(n, breaks):
    nums = []
    for i in range(n):
        a = next_random()
        b = next_random()
        v = 1 + (a * 4 + b % 4) % 100000
        if i > 0:
            alternate = next_random() % breaks != 0
            if (v % 2 != nums[i - 1] % 2) != alternate:
                v = v - 1 if v > 1 else 2
        nums.append(v)
    return nums


def queries_for(n, count):
    out = []
    for _ in range(count):
        a = next_random()
        b = next_random()
        x = (a * 4 + b % 4) % n
        a = next_random()
        b = next_random()
        y = (a * 4 + b % 4) % n
        out.append([min(x, y), max(x, y)])
    return out


def summary(answers, check):
    yes = 0
    for i, a in enumerate(answers):
        if a:
            yes += 1
            check = (check * 31 + i) % 1000000007
    return yes, check


def show(answers):
    return "[" + ", ".join("true" if a else "false" for a in answers) + "]"


def main():
    print(f"{show(is_array_special([3, 4, 1, 2, 6], [[0, 4]]))} {show(is_array_special([4, 3, 1, 6], [[0, 2], [2, 3]]))}")
    nums = draw(100000, 1000)
    queries = queries_for(100000, 100000)
    yes, check = summary(is_array_special(nums, queries), 0)
    print(f"100000 values: {yes} special, checksum {check}")
    total = 0
    check = 0
    for _ in range(2000):
        n = 1 + next_random() % 12
        nums = draw(n, 4)
        count = 1 + next_random() % 10
        yes, check = summary(is_array_special(nums, queries_for(n, count)), check)
        total += yes
    print(f"2000 random arrays: {total} special, checksum {check}")


main()
