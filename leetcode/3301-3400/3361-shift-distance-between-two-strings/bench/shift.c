// LeetCode #3361 -- the bench in C, the ★ arm: prefix sums of the costs
// over the alphabet laid out twice, each letter taking the cheaper way
// round.
#include <stdint.h>
#include <stdio.h>

#define N 100000
#define ROUNDS 240

static int64_t shift_distance(const char *s, const char *t, int64_t n, const int64_t *next_cost, const int64_t *previous_cost) {
    int64_t forward[53] = {0};
    int64_t backward[53] = {0};
    for (int i = 0; i < 52; i++) {
        forward[i + 1] = forward[i] + next_cost[i % 26];
        backward[i + 1] = backward[i] + previous_cost[i % 26];
    }
    int64_t total = 0;
    for (int64_t i = 0; i < n; i++) {
        int x = s[i] - 'a';
        int y = t[i] - 'a';
        int64_t up = forward[y < x ? y + 26 : y] - forward[x];
        int64_t down = backward[x < y ? x + 27 : x + 1] - backward[y + 1];
        total += up < down ? up : down;
    }
    return total;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    // two strings of 10^5 random letters, the constraints' most, and two
    // rows of costs to 10^9, drawn once; then 240 rounds, the r-th with
    // the costs moved r letters on
    int64_t seed = 3361;
    static char s[N + 1], t[N + 1];
    for (int i = 0; i < N; i++) s[i] = (char)('a' + next_random(&seed) % 26);
    for (int i = 0; i < N; i++) t[i] = (char)('a' + next_random(&seed) % 26);
    int64_t next_cost[26], previous_cost[26];
    for (int j = 0; j < 26; j++) {
        int64_t hi = next_random(&seed);
        next_cost[j] = (hi * 32768 + next_random(&seed)) % 1000000001;
    }
    for (int j = 0; j < 26; j++) {
        int64_t hi = next_random(&seed);
        previous_cost[j] = (hi * 32768 + next_random(&seed)) % 1000000001;
    }
    int64_t total = 0, check = 0;
    for (int r = 0; r < ROUNDS; r++) {
        int64_t nexts[26], previous[26];
        for (int j = 0; j < 26; j++) {
            nexts[j] = next_cost[(j + r) % 26];
            previous[j] = previous_cost[(j + r) % 26];
        }
        int64_t got = shift_distance(s, t, N, nexts, previous);
        total += got;
        check = (check * 31 + got) % 1000000007;
    }
    printf("%d rounds over %d letters: sum %lld, checksum %lld\n", ROUNDS, N, (long long)total, (long long)check);
    return 0;
}
