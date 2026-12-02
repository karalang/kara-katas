# LeetCode #3041: Maximize Consecutive Elements in an Array After
# Modification -- the Python mirror of chain.kara: the values sorted,
# then for each value a, the run ending at a + 1 by raising it extends
# the run ending at a, and the run ending at a by keeping it extends the
# run ending at a - 1, a + 1 first.


def max_selected_elements(nums):
    run = {}
    best = 0
    for a in sorted(nums):
        raised = run.get(a, 0) + 1
        run[a + 1] = raised
        kept = run.get(a - 1, 0) + 1
        run[a] = kept
        best = max(best, raised, kept)
    return best


def main():
    first = max_selected_elements([2, 1, 5, 1, 1])
    second = max_selected_elements([1, 4, 7, 10])
    print(f"{first} {second}")
    odd = [1 + 2 * (i % 50000) for i in range(100000)]
    top = [1000000] * 100000
    print(f"{max_selected_elements(odd)} {max_selected_elements(top)}")
    seed = 3041

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    total = check = 0
    for _ in range(20000):
        most = [3, 20, 1000000][nr() % 3]
        n = 1 + nr() % [5, 50, 500][nr() % 3]
        nums = [1 + nr() % most for _ in range(n)]
        length = max_selected_elements(nums)
        total += length
        check = (check * 31 + length) % 1000000007
    print(f"20000 random arrays: {total} selected, checksum {check}")


main()
