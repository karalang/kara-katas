// LeetCode #3309 -- the bench, in C, the same as number.kara: each of the
// six orders of the three numbers joined by shifting left by the next
// one's bit length and or-ing it in, and the largest kept.
#include <stdint.h>
#include <stdio.h>

static int64_t bit_length(int64_t x) {
    return 64 - __builtin_clzll((uint64_t)x);
}

static int64_t join(int64_t a, int64_t b) {
    return (a << bit_length(b)) | b;
}

static int64_t max_good_number(const int64_t *nums) {
    int64_t best = 0;
    for (int i = 0; i < 3; i++) {
        for (int j = 0; j < 3; j++) {
            for (int k = 0; k < 3; k++) {
                if (i != j && j != k && i != k) {
                    int64_t value = join(join(nums[i], nums[j]), nums[k]);
                    if (value > best) {
                        best = value;
                    }
                }
            }
        }
    }
    return best;
}

int main(void) {
    // every triple of values from 1 to 115, in order
    int64_t total = 0, check = 0;
    for (int64_t a = 1; a <= 115; a++) {
        for (int64_t b = 1; b <= 115; b++) {
            for (int64_t c = 1; c <= 115; c++) {
                int64_t nums[3] = {a, b, c};
                int64_t best = max_good_number(nums);
                total += best;
                check = (check * 31 + best) % 1000000007;
            }
        }
    }
    printf("every triple up to 115: sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}
