# Mirror of child.kara (the ★ arm) and its harness.


def number_of_child(n, k):
    r = k % (2 * (n - 1))
    return r if r < n else 2 * (n - 1) - r


def main():
    examples = [(3, 5), (5, 6), (4, 2), (2, 7), (10, 9), (10, 18)]
    answers = [number_of_child(n, k) for n, k in examples]
    print("[" + ", ".join(str(a) for a in answers) + "]")
    total = 0
    check = 0
    for n in range(2, 51):
        for k in range(1, 51):
            child = number_of_child(n, k)
            total += child
            check = (check * 31 + child + 1) % 1000000007
    print(f"2450 pairs: index sum {total}, checksum {check}")


main()
