#!/usr/bin/env python3
# LeetCode #3450: Maximum Students on a Single
# Bench -- Python mirror of the star arm: one
# pass, deduplicating records as (student, bench)
# pairs in a hash set and counting only first
# occurrences per bench in a hash map. The answer
# is the largest per-bench count, or 0 when there
# are no records. O(n) expected time, O(n) space.


def maximum_students_on_a_single_bench(students):
    seen = set()
    counts = {}
    for student, bench in students:
        if (student, bench) not in seen:
            seen.add((student, bench))
            counts[bench] = counts.get(bench, 0) + 1
    return max(counts.values(), default=0)


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    f = maximum_students_on_a_single_bench
    shown = [
        f([[1, 2], [2, 2], [3, 3], [1, 3], [2, 3]]),
        f([[1, 1], [2, 1], [3, 1], [4, 2], [5, 2]]),
        f([[1, 1], [1, 1]]),
        f([]),
        f([[7, 9]]),
        f([[1, 1], [1, 2], [1, 3]]),
        f([[1, 1], [1, 1], [2, 1], [2, 1], [3, 2]]),
        f([[1, 1], [2, 1], [1, 2], [2, 2], [3, 2]]),
        f([[100, 100], [99, 100], [100, 99]]),
        f([[1, 1], [2, 2], [3, 3], [4, 4]]),
        f([[1, 5], [2, 5], [3, 5], [4, 5]]),
        f([[1, 1], [2, 1], [3, 2], [4, 2]]),
        f([[5, 5], [5, 5], [5, 5]]),
    ]
    print(" ".join(str(x) for x in shown))
    # the big case, at the constraint maximum: 100
    # records, record i is [1 + (i * 37) % 50,
    # 1 + (i * 53) % 10].
    big = [[1 + (i * 37) % 50, 1 + (i * 53) % 10] for i in range(100)]
    print(f"big case: {len(big)} records, answer {f(big)}")
    # 2000 random cases: 0..20 records, student
    # 1..8, bench 1..5.
    seed = 3450
    check = 0
    for _case in range(2000):
        seed, r = next_random(seed)
        n = r % 21
        students = []
        for _i in range(n):
            seed, r = next_random(seed)
            student = 1 + r % 8
            seed, r = next_random(seed)
            bench = 1 + r % 5
            students.append([student, bench])
        check = fold_check(check, f(students))
    print(f"2000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
