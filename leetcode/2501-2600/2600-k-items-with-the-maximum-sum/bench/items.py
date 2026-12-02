# LeetCode #2600: K Items With the Maximum Sum -- the ★ arm in Python,
# benched: the same closed form and the same workload as items.kara.

def k_items_with_maximum_sum(ones, zeros, negs, k):
    return min(k, ones) - max(k - ones - zeros, 0)


def main():
    check = 0
    for sweep in range(600):
        for ones in range(51):
            for zeros in range(51):
                for negs in range(51):
                    k = (ones * 7 + zeros * 3 + negs + sweep) % (ones + zeros + negs + 1)
                    check = (check * 31 + k_items_with_maximum_sum(ones, zeros, negs, k) + 100 + sweep) % 1000000007
    print(f"600 sweeps over 132651 bags: checksum {check}")


main()
