# LeetCode #3159 -- mirror of the ★ arm (a_occurrences.kara): the indices
# that hold x listed once, in order, and the q-th occurrence read as
# entry q - 1, or -1 when the list is shorter.


def occurrences_of_element(nums, queries, x):
    at = [i for i, v in enumerate(nums) if v == x]
    return [at[q - 1] if q <= len(at) else -1 for q in queries]


def next_random(seed):
    seed[0] = (seed[0] * 1103515245 + 12345) % 2147483648
    return seed[0] // 65536


def draw(top, seed):
    a = next_random(seed)
    b = next_random(seed)
    return (a * 32768 + b) % top


def summary(answer, check):
    found = 0
    c = check
    for a in answer:
        if a >= 0:
            found += 1
        c = (c * 31 + a + 1) % 1000000007
    return found, c


def fmt(v):
    return "[" + ", ".join(str(a) for a in v) + "]"


def main():
    print(f"{fmt(occurrences_of_element([1, 3, 1, 7], [1, 3, 2, 4], 1))} {fmt(occurrences_of_element([1, 2, 3], [10], 5))}")
    seed = [3159]
    line = []
    for top, reach in [(2, 100000), (100, 1100), (10000, 100)]:
        nums = [1 + draw(top, seed) for _ in range(100000)]
        queries = [1 + draw(reach, seed) for _ in range(100000)]
        found, check = summary(occurrences_of_element(nums, queries, 1), 0)
        line.append(f"{found} ({check})")
    print(" ".join(line))
    found = 0
    check = 0
    for _ in range(3000):
        n = 1 + next_random(seed) % 12
        nums = [1 + next_random(seed) % 3 for _ in range(n)]
        q = 1 + next_random(seed) % 8
        queries = [1 + next_random(seed) % 10 for _ in range(q)]
        x = 1 + next_random(seed) % 4
        f, check = summary(occurrences_of_element(nums, queries, x), check)
        found += f
    print(f"3000 random arrays: {found} found, checksum {check}")


main()
