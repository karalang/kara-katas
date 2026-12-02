// LeetCode #2969: Minimum Number of Coins for Fruits II -- C mirror of
// coins.kara (★): best[i] from the right as fruit i's price plus the
// cheapest next purchase in i + 1 ..= 2i + 2, the window's minimum kept
// in a deque on an array of n + 1 slots, its front growing downward.
#include <stdint.h>
#include <stdio.h>

enum { COUNT = 200, ROUNDS = 5, N = 10000 };

static int64_t minimum_coins(const int64_t *prices, int64_t n) {
    static int64_t best[N + 1], window[N + 1];
    // the deque is window[front .. back], indices rising front to back
    int64_t front = n, back = n;
    best[n] = 0;
    window[n] = n;
    for (int64_t i = n - 1; i >= 0; i--) {
        int64_t reach = 2 * i + 2 < n ? 2 * i + 2 : n;
        while (front <= back && window[back] > reach) back--;
        best[i] = prices[i] + best[front <= back ? window[back] : n];
        while (front <= back && best[window[front]] >= best[i]) front++;
        window[--front] = i;
    }
    return best[0];
}

static int64_t seed = 2969;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static int64_t cases[COUNT][N];

int main(void) {
    for (int c = 0; c < COUNT; c++)
        for (int i = 0; i < N; i++) {
            int64_t hi = next_random();
            cases[c][i] = 1 + (hi * 32768 + next_random()) % 100000;
        }
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++) check = (check * 31 + minimum_coins(cases[c], N) + round) % 1000000007;
    printf("%d lists of %d prices, %d rounds: checksum %lld\n", COUNT, N, ROUNDS, (long long)check);
    return 0;
}
