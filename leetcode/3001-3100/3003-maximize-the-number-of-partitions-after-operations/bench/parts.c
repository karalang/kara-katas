// LeetCode #3003: Maximize the Number of Partitions After Operations --
// the bench twin of parts.kara: the greedy cut scanned from each end,
// and each place's two open pieces joined through it.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define COUNT 200
#define N 10000
#define ROUNDS 20

typedef struct {
    int64_t closed, mask, size;
} State;

static void scan(const int64_t *letters, int n, int64_t k, State *states) {
    int64_t closed = 0, mask = 0, size = 0;
    for (int i = 0; i < n; i++) {
        states[i] = (State){closed, mask, size};
        int64_t bit = (int64_t)1 << letters[i];
        if ((mask & bit) == 0) {
            if (size == k) {
                closed++;
                mask = 0;
                size = 0;
            }
            mask |= bit;
            size++;
        }
    }
}

static int64_t max_partitions_after_operations(const char *s, int n, int64_t k) {
    int64_t *letters = malloc(sizeof(int64_t) * n);
    int64_t *reversed = malloc(sizeof(int64_t) * n);
    State *left = malloc(sizeof(State) * n);
    State *right = malloc(sizeof(State) * n);
    for (int i = 0; i < n; i++) letters[i] = s[i] - 'a';
    for (int i = 0; i < n; i++) reversed[i] = letters[n - 1 - i];
    scan(letters, n, k, left);
    scan(reversed, n, k, right);
    int64_t best = 0;
    for (int i = 0; i < n; i++) {
        State l = left[i], r = right[n - 1 - i];
        int64_t joined = __builtin_popcountll(l.mask | r.mask);
        int64_t pieces = l.closed + r.closed + 2;
        int64_t room = joined + 1 < 26 ? joined + 1 : 26;
        if (l.size == k && r.size == k && joined < 26) {
            pieces++;
        } else if (room <= k) {
            pieces--;
        }
        if (pieces > best) best = pieces;
    }
    free(letters);
    free(reversed);
    free(left);
    free(right);
    return best;
}

static int64_t seed = 3003;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    char *strings = malloc((size_t)COUNT * N);
    int64_t ks[COUNT];
    const int64_t alphabets[3] = {3, 6, 26};
    for (int c = 0; c < COUNT; c++) {
        int64_t alphabet = alphabets[next_random() % 3];
        for (int i = 0; i < N; i++) strings[(int64_t)c * N + i] = (char)('a' + next_random() % alphabet);
        ks[c] = 1 + next_random() % 26;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++) {
        for (int c = 0; c < COUNT; c++) {
            check = (check * 31 + max_partitions_after_operations(strings + (int64_t)c * N, N, ks[c]) + round) % 1000000007;
        }
    }
    printf("%d strings of %d letters, %d rounds: checksum %lld\n", COUNT, N, ROUNDS, (long long)check);
    free(strings);
    return 0;
}
