#!/usr/bin/env python3
# LeetCode #3501: Maximize Active Section with
# Trade II -- Python mirror of the star arm:
# zero groups plus a sparse table over adjacent
# pair sums. Each answer is the total number of
# '1's plus the best adjacent zero-group pair
# sum inside the query (edge pairs scored with
# clipped lengths, interior pairs by O(1)
# range-max), or just the total when no pair
# fits.


def max_active_sections(s, queries):
    n = len(s)
    ones = 0
    starts = []
    lens = []
    gid = [-1] * n
    for i, ch in enumerate(s):
        if ch == "1":
            ones += 1
        elif i > 0 and s[i - 1] == "0":
            lens[-1] += 1
        else:
            starts.append(i)
            lens.append(1)
        gid[i] = len(starts) - 1
    m = len(starts)
    logs = [0] * (m + 1)
    for i in range(2, m + 1):
        logs[i] = logs[i // 2] + 1
    st = []
    if m >= 2:
        st.append([lens[p] + lens[p + 1] for p in range(m - 1)])
        k = 1
        while (1 << k) <= m - 1:
            half = 1 << (k - 1)
            prev = st[k - 1]
            st.append(
                [
                    max(prev[p], prev[p + half])
                    for p in range(m - (1 << k))
                ]
                + [0] * ((1 << k) - 1)
            )
            k += 1
    ans = []
    for l, r in queries:
        gl = gid[l] if s[l] == "0" else gid[l] + 1
        gr = gid[r]
        if gr - gl < 1:
            ans.append(ones)
            continue
        left_len = (
            starts[gl] + lens[gl] - l if s[l] == "0" else lens[gl]
        )
        right_len = (
            r - starts[gr] + 1 if s[r] == "0" else lens[gr]
        )
        gain = left_len + (
            right_len if gr == gl + 1 else lens[gl + 1]
        )
        if gr - 1 > gl:
            gain = max(gain, lens[gr - 1] + right_len)
        lo, hi = gl + 1, gr - 2
        if lo <= hi:
            k = logs[hi - lo + 1]
            gain = max(
                gain,
                st[k][lo],
                st[k][hi - (1 << k) + 1],
            )
        ans.append(ones + gain)
    return ans


def fold_check(check, got):
    return (check * 131 + got) % 1000000007


def next_random(seed):
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed, seed // 65536


def random_string(seed, n):
    chars = []
    for _i in range(n):
        seed, r = next_random(seed)
        chars.append("0" if r % 2 == 0 else "1")
    return seed, "".join(chars)


def random_queries(seed, n, q):
    queries = []
    for _i in range(q):
        seed, r = next_random(seed)
        l = r % n
        seed, r = next_random(seed)
        queries.append([l, l + r % (n - l)])
    return seed, queries


def main():
    shown = []
    shown += max_active_sections("01", [[0, 1]])
    shown += max_active_sections(
        "0100", [[0, 3], [0, 2], [1, 3], [2, 3]]
    )
    shown += max_active_sections(
        "1000100", [[1, 5], [0, 6], [0, 4]]
    )
    shown += max_active_sections(
        "01010", [[0, 3], [1, 4], [1, 3]]
    )
    shown += max_active_sections("0", [[0, 0]])
    shown += max_active_sections("1", [[0, 0]])
    shown += max_active_sections("000", [[0, 2]])
    shown += max_active_sections("111", [[0, 2]])
    shown += max_active_sections("010", [[0, 2]])
    shown += max_active_sections(
        "00100", [[0, 4], [1, 3], [0, 2]]
    )
    shown += max_active_sections("10101", [[0, 4]])
    shown += max_active_sections("1001", [[0, 3]])
    shown += max_active_sections("010010", [[0, 5]])
    shown += max_active_sections(
        "00100100", [[0, 7], [2, 5]]
    )
    print(" ".join(str(x) for x in shown))
    # the big line: a string of length 100000 (the
    # constraint maximum) with 100 random queries
    # from the LCG (seed 1234567: bits first, then
    # l/r per query). The checksum folds in every
    # answer.
    seed, big = random_string(1234567, 100000)
    seed, big_queries = random_queries(seed, 100000, 100)
    check = 0
    for x in max_active_sections(big, big_queries):
        check = fold_check(check, x)
    print(f"big case: checksum {check}")
    # 1000 random cases from the LCG (seed 3501),
    # within the constraints: length in 1..=20
    # drawn first, then the bits, then the query
    # count in 1..=10, then l/r per query. Every
    # answer is folded into the checksum.
    seed = 3501
    check = 0
    for _case in range(1000):
        seed, r = next_random(seed)
        n = 1 + r % 20
        seed, s = random_string(seed, n)
        seed, r = next_random(seed)
        q = 1 + r % 10
        seed, queries = random_queries(seed, n, q)
        for x in max_active_sections(s, queries):
            check = fold_check(check, x)
    print(f"1000 random cases: checksum {check}")


if __name__ == "__main__":
    main()
