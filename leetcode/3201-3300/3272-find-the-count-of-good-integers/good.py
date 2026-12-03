# LeetCode #3272 -- Python mirror of good.kara: every palindrome of n
# digits from its first half, those k divides gathered by their sorted
# digits, each multiset counting its arrangements with no leading zero.


def factorial(n):
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result


def count_good_integers(n, k):
    half = (n + 1) // 2
    low = 1
    for _ in range(1, half):
        low *= 10
    seen = set()
    for first in range(low, low * 10):
        text = str(first)
        tail = "".join(list(reversed(text))[n % 2:])
        palindrome = text + tail
        if int(palindrome) % k == 0:
            seen.add("".join(sorted(palindrome)))
    total = 0
    for key in seen:
        counts = [0] * 10
        for c in key:
            counts[ord(c) - ord("0")] += 1
        arrangements = factorial(n)
        for c in counts:
            arrangements //= factorial(c)
        if counts[0] > 0:
            leading = factorial(n - 1) // factorial(counts[0] - 1)
            for d in range(1, 10):
                leading //= factorial(counts[d])
            arrangements -= leading
        total += arrangements
    return total


# ---- the harness: the same in every arm --------------------------------

def main():
    examples = [count_good_integers(3, 5), count_good_integers(1, 4), count_good_integers(5, 6)]
    print("[" + ", ".join(str(x) for x in examples) + "]")
    for n in range(1, 11):
        counts = [count_good_integers(n, k) for k in range(1, 10)]
        print(f"n = {n}: [" + ", ".join(str(x) for x in counts) + "]")


main()
