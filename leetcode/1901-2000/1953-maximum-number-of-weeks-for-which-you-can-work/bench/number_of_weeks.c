// LeetCode #1953 bench: ten lists of 10^5 projects built once, five of
// random sizes up to 10^9 and five of sizes up to 100 with one of 10^9
// among them, then 1000 calls of the ★ arm, each on the list the checksum
// so far picks.
#include <stdint.h>
#include <stdio.h>

#define N 100000

// only the largest project can strand milestones
static int64_t number_of_weeks(const int64_t *m, int n) {
    int64_t total = 0, largest = 0;
    for (int i = 0; i < n; i++) {
        total += m[i];
        if (m[i] > largest) largest = m[i];
    }
    int64_t rest = total - largest;
    return largest <= rest + 1 ? total : 2 * rest + 1;
}

static int64_t seed = 1953;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    static int64_t lists[10][N];
    for (int k = 0; k < 10; k++) {
        int64_t top = k % 2 == 0 ? 1000000000 : 100;
        for (int i = 0; i < N; i++) {
            int64_t a = next_random();
            int64_t b = next_random();
            lists[k][i] = 1 + (a * 32768 + b) % top;
        }
        if (k % 2 == 1) lists[k][k * 1000] = 1000000000;
    }
    int64_t check = 0;
    for (int c = 0; c < 1000; c++) check = (check * 31 + number_of_weeks(lists[check % 10], N)) % 1000000007;
    printf("1000 calls: checksum %lld\n", (long long)check);
    return 0;
}
