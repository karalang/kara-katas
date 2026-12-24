// LeetCode #1868 bench -- C: the star arm (two pointers over both
// encodings) on 100 rounds of 20000 pairs of frequency 5 against
// 25000 pairs of frequency 4, values 1 to 100 from the LCG.
#include <stdio.h>

#define N1 20000
#define N2 25000

static int val1[N1], val2[N2];
static int out_val[N1 + N2];
static long long out_freq[N1 + N2];

int main(void) {
    long long seed = 1868;
    long long check = 0;
    for (int round = 0; round < 100; round++) {
        for (int i = 0; i < N1; i++) {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            val1[i] = 1 + (int)((seed / 65536) % 100);
        }
        for (int j = 0; j < N2; j++) {
            seed = (seed * 1103515245 + 12345) % 2147483648;
            val2[j] = 1 + (int)((seed / 65536) % 100);
        }
        int i = 0, j = 0, n = 0;
        long long rem1 = 5, rem2 = 4;
        while (i < N1 && j < N2) {
            long long take = rem1 < rem2 ? rem1 : rem2;
            int prod = val1[i] * val2[j];
            if (n > 0 && out_val[n - 1] == prod) {
                out_freq[n - 1] += take;
            } else {
                out_val[n] = prod;
                out_freq[n] = take;
                n++;
            }
            rem1 -= take;
            rem2 -= take;
            if (rem1 == 0) { i++; rem1 = 5; }
            if (rem2 == 0) { j++; rem2 = 4; }
        }
        check = (check * 131 + n) % 1000000007;
        for (int t = 0; t < n; t++) {
            check = (check * 131 + out_val[t]) % 1000000007;
            check = (check * 131 + out_freq[t]) % 1000000007;
        }
    }
    printf("100 rounds of 20000x25000 pairs: checksum %lld\n", check);
    return 0;
}
