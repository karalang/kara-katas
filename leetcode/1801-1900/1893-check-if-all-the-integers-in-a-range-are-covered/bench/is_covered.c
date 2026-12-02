// LeetCode #1893: Check if All the Integers in a Range Are Covered -- the bench
// in C: the same ★ algorithm and workload as is_covered.kara.
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>

#define CASES 1000
#define M 50

static int64_t ranges[CASES][M][2];
static int64_t lefts[CASES], rights[CASES];

static bool is_covered(int64_t rs[M][2], int64_t m, int64_t left, int64_t right) {
    int64_t diff[52] = {0};
    for (int64_t i = 0; i < m; i++) {
        diff[rs[i][0]] += 1;
        diff[rs[i][1] + 1] -= 1;
    }
    int64_t held = 0;
    for (int64_t x = 1; x < 51; x++) {
        held += diff[x];
        if (x >= left && x <= right && held == 0) return false;
    }
    return true;
}

static int64_t seed = 1893;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t min64(int64_t a, int64_t b) { return a < b ? a : b; }

int main(void) {
    for (int c = 0; c < CASES; c++) {
        for (int i = 0; i < M; i++) {
            int64_t a = 1 + next_random() % 50;
            int64_t b = min64(a + next_random() % 4, 50);
            ranges[c][i][0] = a;
            ranges[c][i][1] = b;
        }
        int64_t a = 1 + next_random() % 50;
        int64_t b = min64(a + next_random() % 8, 50);
        lefts[c] = a;
        rights[c] = b;
    }
    int64_t check = 0;
    for (int64_t call = 0; call < 1000000; call++) {
        int64_t c = (check * 7 + call) % CASES;
        check = (check * 31 + (is_covered(ranges[c], M, lefts[c], rights[c]) ? 2 : 1)) % 1000000007;
    }
    printf("1000000 calls: checksum %lld\n", (long long)check);
    return 0;
}
