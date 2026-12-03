# LeetCode #3272 -- the bench, in Python, the same as good.kara: every palindrome of n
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


def main():
    # every n from 1 to 10 and k from 1 to 9, the constraints' whole
    # range, 3 rounds
    total = 0
    check = 0
    for _ in range(3):
        for n in range(1, 11):
            for k in range(1, 10):
                count = count_good_integers(n, k)
                total += count
                check = (check * 31 + count) % 1000000007
    print(f"90 cases, 3 rounds: count sum {total}, checksum {check}")


main()
