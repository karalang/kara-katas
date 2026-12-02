# LeetCode #3159 -- the ★ arm in Python: the indices that hold x listed
# once, in order, and the q-th occurrence read as entry q - 1, or -1 when
# the list is shorter.


def occurrences_of_element(nums, queries, x):
    at = []
    for i, v in enumerate(nums):
        if v == x:
            at.append(i)
    return [at[q - 1] if q <= len(at) else -1 for q in queries]


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def draw(top, seed):
    a = next_random(seed)
    b = next_random(seed)
    return (a * 32768 + b) % top


def main():
    seed = [3159]
    cases = []
    for top, reach in [(2, 100000), (10, 11000), (100, 1100), (10000, 100)]:
        nums = [1 + draw(top, seed) for _ in range(100000)]
        queries = [1 + draw(reach, seed) for _ in range(100000)]
        cases.append((nums, queries))
    found = 0
    check = 0
    for _ in range(60):
        for nums, queries in cases:
            for a in occurrences_of_element(nums, queries, 1):
                if a >= 0:
                    found += 1
                check = (check * 31 + a + 1) % 1000000007
    print(f"4 arrays of 100000 values with 100000 queries, 60 rounds: {found} found, checksum {check}")


main()
