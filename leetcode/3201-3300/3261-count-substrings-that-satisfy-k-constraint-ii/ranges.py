# LeetCode #3261 -- Python mirror of the starred arm: the smallest valid
# left end for each right end, a prefix table, and a binary search for
# where the left ends reach the range's start.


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
    return "".join("1" if next_random() % one_in == 0 else "0" for _ in range(count))


def random_queries(n, count):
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


def summary(answers):
    total = check = 0
    for a in answers:
        total += a
        check = (check * 31 + a) % 1000000007
    return total, check


def show(values):
    return "[" + ", ".join(str(v) for v in values) + "]"


def main():
    print(show(count_k_constraint_substrings("0001111", 2, [[0, 6]])))
    print(show(count_k_constraint_substrings("010101", 1, [[0, 5], [1, 4], [2, 3]])))
    print(show(count_k_constraint_substrings("1100", 1, [[0, 0], [3, 3], [1, 2], [0, 3]])))
    random = digits_of(100000, 2)
    alternate = "10" * 50000
    queries = random_queries(100000, 100000)
    whole = [[0, 99999]]
    for s, k in [(random, 1), (random, 50), (random, 5000), (alternate, 3)]:
        t, c = summary(count_k_constraint_substrings(s, k, queries))
        print(f"({t}, {c}) {show(count_k_constraint_substrings(s, k, whole))}")
    total = check = 0
    for _ in range(1000):
        n = 1 + next_random() % 30
        one_in = 1 + next_random() % 4
        k = 1 + next_random() % n
        s = digits_of(n, one_in)
        queries = random_queries(n, 20)
        t, c = summary(count_k_constraint_substrings(s, k, queries))
        total += t
        check = (check * 31 + c) % 1000000007
    print(f"1000 random strings: substring sum {total}, checksum {check}")


main()
