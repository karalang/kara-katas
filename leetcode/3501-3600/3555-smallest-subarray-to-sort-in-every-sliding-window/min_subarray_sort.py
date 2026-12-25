#!/usr/bin/env python3
# LeetCode #3555: Smallest Subarray
# to Sort in Every Sliding Window --
# Python mirror of the star arm:
# prefix-max and suffix-min boundary
# scans per window. A position is
# unsettled when a larger element
# stands before it or a smaller one
# after it; the answer for a window
# is the span from the first to the
# last unsettled position, or 0 when
# there is none. Output is
# byte-identical to the Kara arms.


def min_subarray_sort(nums, k):
    answer = []
    if k < 1 or k > len(nums):
        return answer
    for s in range(len(nums) - k + 1):
        window = nums[s:s + k]
        prefix_max = [0] * k
        suffix_min = [0] * k
        for i in range(k):
            if i == 0:
                prefix_max[i] = window[i]
            else:
                prefix_max[i] = max(
                    prefix_max[i - 1],
                    window[i])
        for i in range(k - 1, -1, -1):
            if i == k - 1:
                suffix_min[i] = window[i]
            else:
                suffix_min[i] = min(
                    suffix_min[i + 1],
                    window[i])
        first = -1
        last = -1
        for i in range(k):
            unsettled = (
                (i > 0
                 and prefix_max[i - 1]
                 > window[i])
                or (i + 1 < k
                    and suffix_min[i + 1]
                    < window[i]))
            if unsettled:
                if first < 0:
                    first = i
                last = i
        if first < 0:
            answer.append(0)
        else:
            answer.append(last - first + 1)
    return answer


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_case(seed):
    seed, draw = next_random(seed)
    n = 1 + draw % 9
    seed, draw = next_random(seed)
    k = 1 + draw % n
    nums = []
    for _ in range(n):
        seed, draw = next_random(seed)
        nums.append(1 + draw % 5)
    return seed, nums, k


def fold_check(check, got):
    return (check * 131 + got + 1) % 1000000007


def fold_vec(check, answer):
    for got in answer:
        check = fold_check(check, got)
    return check


def show(answer):
    return "[" + ",".join(
        str(x) for x in answer) + "]"


def main():
    cases = [
        [1, 3, 2, 4, 5],
        [5, 4, 3, 2, 1],
        [1],
        [1000000],
        [1, 2, 3, 4],
        [1, 2, 3, 4],
        [4, 3, 2, 1],
        [4, 3, 2, 1],
        [2, 1],
        [1, 1],
        [2, 2, 1],
        [1, 3, 2, 2],
        [2, 1, 1],
        [1, 2, 1, 2],
        [3, 1, 2],
        [2, 3, 1],
        [1, 3, 2],
        [5, 1, 4, 2, 3],
        [5, 1, 4, 2, 3],
        [7, 7, 7],
        [1000000, 1, 1000000],
        [2, 1, 2, 1, 2],
        [3, 3, 2, 2, 1, 1],
        [3, 3, 2, 2, 1, 1],
        [5, 4, 3],
    ]
    ks = [3, 4, 1, 1, 4, 2, 4, 2, 2, 2,
          3, 4, 3, 3, 3, 3, 2, 5, 3, 2,
          3, 3, 6, 3, 1]
    shown = [show(min_subarray_sort(c, k))
             for c, k in zip(cases, ks)]
    print(" ".join(shown))
    big = 0
    base = [1, 2, 3]
    for a in range(3):
        for b in range(3):
            for c in range(3):
                for d in range(3):
                    for e in range(3):
                        nums = [base[a], base[b],
                                base[c], base[d],
                                base[e]]
                        for k in range(1, 6):
                            big = fold_vec(
                                big,
                                min_subarray_sort(
                                    nums, k))
    eight = [1, 1, 2, 3, 3, 5, 8, 13]
    for r in range(8):
        nums = [eight[(i + r) % 8]
                for i in range(8)]
        for k in (3, 5, 8):
            big = fold_vec(
                big,
                min_subarray_sort(nums, k))
    for k in (3, 5, 8):
        big = fold_vec(
            big,
            min_subarray_sort(
                eight[::-1], k))
    for i in range(8):
        for j in range(i + 1, 8):
            nums = eight[:]
            nums[i], nums[j] = nums[j], nums[i]
            for k in (3, 5, 8):
                big = fold_vec(
                    big,
                    min_subarray_sort(
                        nums, k))
    print(f"big case: checksum {big}")
    seed = 3555
    check = 0
    for _case in range(1000):
        seed, nums, k = random_case(seed)
        check = fold_vec(
            check,
            min_subarray_sort(nums, k))
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
