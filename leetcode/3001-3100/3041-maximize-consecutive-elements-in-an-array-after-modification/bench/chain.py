# LeetCode #3041: Maximize Consecutive Elements in an Array After
# Modification -- the bench twin of chain.kara: the values sorted, then
# for each value a, the run ending at a + 1 by raising it extends the
# run ending at a, and the run ending at a by keeping it extends the run
# ending at a - 1, a + 1 first. Runs kept in a dict.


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
    count, size = 50, 100000
    seed = 3041

    def nr():
        nonlocal seed
        seed = (seed * 1103515245 + 12345) % 2147483648
        return seed // 65536

    cases = [[1 + nr() % 150000 for _ in range(size)] for _ in range(count)]
    check = 0
    for nums in cases:
        check = (check * 31 + max_selected_elements(nums)) % 1000000007
    print(f"{count} arrays of {size} values: checksum {check}")


main()
