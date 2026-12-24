#!/usr/bin/env python3
# LeetCode #3450 bench -- Python: the star arm
# (one pass, (student, bench) pairs deduplicated
# in a hash set, first occurrences counted per
# bench in a hash map) on 40 random cases from
# the LCG: 4000..8000 records each, student
# 1..5000, bench 1..100. The checksum folds in
# each case's answer. Generation is inside the
# timed region.


def maximum_students_on_a_single_bench(students):
    seen = set()
    counts = {}
    for student, bench in students:
        if (student, bench) not in seen:
            seen.add((student, bench))
            counts[bench] = counts.get(bench, 0) + 1
    return max(counts.values(), default=0)


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def main():
    seed = 3450
    check = 0
    for _case in range(40):
        seed, r = next_random(seed)
        n = 4000 + r % 4001
        students = []
        for _i in range(n):
            seed, r = next_random(seed)
            student = 1 + r % 5000
            seed, r = next_random(seed)
            bench = 1 + r % 100
            students.append([student, bench])
        check = (check * 131 + maximum_students_on_a_single_bench(students)) % 1000000007
    print(f"40 queries: checksum {check}")


if __name__ == "__main__":
    main()
