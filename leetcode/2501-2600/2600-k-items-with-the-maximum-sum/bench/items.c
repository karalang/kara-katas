// LeetCode #2600: K Items With the Maximum Sum -- the ★ arm in C, benched:
// the same closed form and the same workload as items.kara.

#include <stdint.h>
#include <stdio.h>

static int64_t k_items_with_maximum_sum(int64_t ones, int64_t zeros, int64_t negs, int64_t k) {
    (void)negs;
    int64_t taken = k < ones ? k : ones;
    int64_t forced = k - ones - zeros > 0 ? k - ones - zeros : 0;
    return taken - forced;
}

int main(void) {
    int64_t check = 0;
    for (int64_t sweep = 0; sweep < 600; sweep++)
        for (int64_t ones = 0; ones <= 50; ones++)
            for (int64_t zeros = 0; zeros <= 50; zeros++)
                for (int64_t negs = 0; negs <= 50; negs++) {
                    int64_t k = (ones * 7 + zeros * 3 + negs + sweep) % (ones + zeros + negs + 1);
                    check = (check * 31 + k_items_with_maximum_sum(ones, zeros, negs, k) + 100 + sweep) % 1000000007;
                }
    printf("600 sweeps over 132651 bags: checksum %lld\n", (long long)check);
    return 0;
}
