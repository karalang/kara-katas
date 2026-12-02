# LeetCode #2600: K Items With the Maximum Sum -- a Python mirror of the
# ★ arm (items.kara): the 1s taken, less the -1s that k still reaches
# once the 1s and 0s are used up. Prints the same output as every arm.


def k_items_with_maximum_sum(ones, zeros, negs, k):
    return min(k, ones) - max(k - ones - zeros, 0)


# ---- test harness ---------------------------------------------------------

def main():
    fixed = [(3, 2, 0, 2), (3, 2, 0, 4), (0, 0, 0, 0), (50, 50, 50, 150), (0, 0, 50, 50), (1, 0, 1, 2)]
    for ones, zeros, negs, k in fixed:
        print(f"{ones} ones, {zeros} zeros, {negs} -1s, k {k} -> {k_items_with_maximum_sum(ones, zeros, negs, k)}")
    cases = total = check = 0
    for ones in range(11):
        for zeros in range(11):
            for negs in range(11):
                for k in range(ones + zeros + negs + 1):
                    answer = k_items_with_maximum_sum(ones, zeros, negs, k)
                    cases += 1
                    total += answer
                    check = (check * 31 + answer + 100) % 1000000007
    print(f"{cases} cases with up to 10 of each: total {total}, checksum {check}")


main()
