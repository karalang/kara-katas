# LeetCode #3355 -- the bench in Python, the ★ arm: a difference array marks where
# each query's range begins and ends, its running sum is how many
# queries reach each place, and every place needs at least its value.


def is_zero_array(nums, queries):
    n = len(nums)
    delta = [0] * (n + 1)
    for l, r in queries:
        delta[l] += 1
        delta[r + 1] -= 1
    reach = 0
    for i in range(n):
        reach += delta[i]
        if reach < nums[i]:
            return False
    return True


# ---- the bench ----------------------------------------------------------

def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def main():
    # 10^5 random ranges over 10^5 places, the constraints' most, drawn
    # once, and each value its place's reach; then 400 rounds, each setting
    # one place to its reach plus 0 or 1 by turns and answering again
    seed = [3355]
    n = 100000
    queries = []
    for _ in range(n):
        a = next_random(seed) % n
        b = next_random(seed) % n
        queries.append([min(a, b), max(a, b)])
    delta = [0] * (n + 1)
    for l, r in queries:
        delta[l] += 1
        delta[r + 1] -= 1
    exact = []
    reach = 0
    for i in range(n):
        reach += delta[i]
        exact.append(reach)
    nums = exact[:]
    trues = 0
    check = 0
    for r in range(400):
        at = r * 7919 % n
        nums[at] = exact[at] + r % 2
        got = 1 if is_zero_array(nums, queries) else 0
        nums[at] = exact[at]
        trues += got
        check = (check * 31 + got + 1) % 1000000007
    print(f"400 rounds over 100000 ranges: {trues} true, checksum {check}")


main()
