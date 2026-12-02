// LeetCode #1860: Incremental Memory Leak -- the bench in C: the ★ arm over
// 6000 calls on 1000 pairs of sticks of up to 2^31 - 1 bits, built once,
// each call's pair drawn from the checksum so far.
#include <stdint.h>
#include <stdio.h>

static void mem_leak(int64_t memory1, int64_t memory2, int64_t out[3]) {
    int64_t first = memory1, second = memory2, i = 1;
    for (;;) {
        if (first >= second) {
            if (first < i) break;
            first -= i;
        } else {
            if (second < i) break;
            second -= i;
        }
        i++;
    }
    out[0] = i;
    out[1] = first;
    out[2] = second;
}

static int64_t seed = 1860;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t wide_random(void) {
    int64_t high = next_random();
    return high * 32768 + next_random();
}

static int64_t pairs[1000][2];

int main(void) {
    for (int p = 0; p < 1000; p++) {
        pairs[p][0] = wide_random() % 2147483648LL;
        pairs[p][1] = wide_random() % 2147483648LL;
    }
    int64_t check = 0;
    for (int64_t call = 0; call < 6000; call++) {
        int64_t *p = pairs[(check * 7 + call) % 1000];
        int64_t out[3];
        mem_leak(p[0], p[1], out);
        for (int k = 0; k < 3; k++) check = (check * 31 + out[k]) % 1000000007;
    }
    printf("6000 calls: checksum %lld\n", (long long)check);
    return 0;
}
