// LeetCode #3483 bench -- C: the star arm (a
// frequency table over digit values, borrowed from
// and restored as the hundreds 1..9, tens 0..9 and
// even units digits are chosen) on 80000 random digit
// arrays of length 10 from the LCG, each digit 0..9.
// The checksum folds in each answer.
#include <stdio.h>

static long long total_numbers(const long long *digits) {
    long long freq[10] = {0};
    for (int i = 0; i < 10; i++) freq[digits[i]] += 1;
    long long ans = 0;
    for (int h = 1; h < 10; h++) {
        if (freq[h] > 0) {
            freq[h] -= 1;
            for (int t = 0; t < 10; t++) {
                if (freq[t] > 0) {
                    freq[t] -= 1;
                    for (int u = 0; u < 10; u += 2) {
                        if (freq[u] > 0) ans += 1;
                    }
                    freq[t] += 1;
                }
            }
            freq[h] += 1;
        }
    }
    return ans;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3483;
    long long check = 0;
    for (int c = 0; c < 80000; c++) {
        long long digits[10];
        for (int i = 0; i < 10; i++)
            digits[i] = next_random(&seed) % 10;
        check = (check * 131 + total_numbers(digits)) % 1000000007;
    }
    printf("80000 random cases: checksum %lld\n", check);
    return 0;
}
