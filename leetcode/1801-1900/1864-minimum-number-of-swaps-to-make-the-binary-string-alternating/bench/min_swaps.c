// LeetCode #1864: Minimum Number of Swaps to Make the Binary String
// Alternating -- the bench in C: the same ★ algorithm and workload as
// min_swaps.kara.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t seed = 1864;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t swaps_to(const char *s, int64_t n, char first) {
    int64_t misplaced_ones = 0;
    for (int64_t i = 0; i < n; i++) {
        char want = i % 2 == 0 ? first : (first == '0' ? '1' : '0');
        if (s[i] == '1' && want == '0') misplaced_ones++;
    }
    return misplaced_ones;
}

static int64_t min_swaps(const char *s, int64_t n) {
    int64_t ones = 0;
    for (int64_t i = 0; i < n; i++) ones += s[i] == '1';
    int64_t zeros = n - ones;
    if (llabs(ones - zeros) > 1) return -1;
    if (ones > zeros) return swaps_to(s, n, '1');
    if (zeros > ones) return swaps_to(s, n, '0');
    int64_t a = swaps_to(s, n, '0'), b = swaps_to(s, n, '1');
    return a < b ? a : b;
}

int main(void) {
    static char strings[100][1000];
    static int64_t lens[100];
    for (int k = 0; k < 100; k++) {
        int64_t n = 0;
        for (int i = 0; i < 500; i++) strings[k][n++] = '1';
        for (int i = 0; i < 500 - k % 2; i++) strings[k][n++] = '0';
        lens[k] = n;
        for (int64_t i = n - 1; i >= 1; i--) {
            int64_t j = next_random() % (i + 1);
            char t = strings[k][i];
            strings[k][i] = strings[k][j];
            strings[k][j] = t;
        }
    }
    int64_t check = 0;
    for (int64_t call = 0; call < 100000; call++) {
        int64_t k = (check * 7 + call) % 100;
        check = (check * 31 + min_swaps(strings[k], lens[k]) + 1) % 1000000007;
    }
    printf("100000 calls: checksum %lld\n", (long long)check);
    return 0;
}
