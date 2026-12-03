# LeetCode #3261 -- the smallest valid left end for each right end, a
# prefix table, and a binary search for where the left ends reach the
# range's start. The bench, in Python.


def count_k_constraint_substrings(s, k, queries):
    digits = list(s)
    n = len(digits)
    left = [0] * n
    prefix = [0] * (n + 1)
    count = [0, 0]
    start = 0
    for i in range(n):
        count[1 if digits[i] == "1" else 0] += 1
        while count[0] > k and count[1] > k:
            count[1 if digits[start] == "1" else 0] -= 1
            start += 1
        left[i] = start
        prefix[i + 1] = prefix[i] + i - start + 1
    answers = []
    for l, r in queries:
        low, high = l, r + 1
        while low < high:
            middle = (low + high) // 2
            if left[middle] >= l:
                high = middle
            else:
                low = middle + 1
        cut = low
        length = cut - l
        answers.append(length * (length + 1) // 2 + prefix[r + 1] - prefix[cut])
    return answers


seed = 3261


def next_random():
    global seed
    seed = (seed * 1103515245 + 12345) % 2147483648
    return seed // 65536


def digits_of(count, one_in):
    # each digit a 1 one time in one_in, else a 0
    return "".join("1" if next_random() % one_in == 0 else "0" for _ in range(count))


def random_queries(n, count):
    # count ranges [l, r] inside 0 .. n - 1; a bound is drawn from two
    # random numbers, since one reaches only 32767
    queries = []
    for _ in range(count):
        x = next_random()
        y = next_random()
        a = (x * 32768 + y) % n
        x = next_random()
        y = next_random()
        b = (x * 32768 + y) % n
        queries.append([min(a, b), max(a, b)])
    return queries


def main():
    # 12 strings of 100000 digits with 100000 ranges each, the
    # constraints' most, a 1 one time in 1 to 4, k from 1 to 100, all
    # drawn before any is answered
    cases = []
    for _ in range(12):
        one_in = 1 + next_random() % 4
        s = digits_of(100000, one_in)
        k = 1 + next_random() % 100
        cases.append((s, k, random_queries(100000, 100000)))
    total = check = 0
    for s, k, queries in cases:
        for a in count_k_constraint_substrings(s, k, queries):
            total += a
            check = (check * 31 + a) % 1000000007
    print(f"12 strings of 100000 digits, 100000 ranges each: substring sum {total}, checksum {check}")


main()
