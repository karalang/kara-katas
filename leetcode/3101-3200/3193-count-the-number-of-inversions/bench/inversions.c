// Mirror of inversions.kara (the ★ arm) and its bench.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

#define MOD 1000000007LL
#define N 300
#define CASES 40

static int64_t seed = 3193;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t number_of_permutations(int64_t n, int64_t (*requirements)[2], int64_t count) {
    int64_t *need = malloc(n * sizeof(int64_t));
    for (int64_t i = 0; i < n; i++) need[i] = -1;
    int64_t top = 0;
    for (int64_t r = 0; r < count; r++) {
        need[requirements[r][0]] = requirements[r][1];
        if (requirements[r][1] > top) top = requirements[r][1];
    }
    int64_t *ways = calloc(top + 1, sizeof(int64_t));
    int64_t *prefix = malloc((top + 2) * sizeof(int64_t));
    ways[0] = need[0] > 0 ? 0 : 1;
    for (int64_t i = 1; i < n; i++) {
        prefix[0] = 0;
        for (int64_t j = 0; j <= top; j++) prefix[j + 1] = (prefix[j] + ways[j]) % MOD;
        for (int64_t j = 0; j <= top; j++) {
            int64_t low = j - i > 0 ? j - i : 0;
            ways[j] = (prefix[j + 1] - prefix[low] + MOD) % MOD;
        }
        if (need[i] >= 0)
            for (int64_t j = 0; j <= top; j++)
                if (j != need[i]) ways[j] = 0;
    }
    int64_t answer = ways[need[n - 1]];
    free(need);
    free(ways);
    free(prefix);
    return answer;
}

// requirements read off a permutation of 0 .. n - 1 made by `swaps`
// random swaps of neighbours; returns how many
static int64_t draw(int64_t n, int64_t swaps, int spoil, int64_t (*requirements)[2]) {
    int64_t perm[N];
    for (int64_t i = 0; i < n; i++) perm[i] = i;
    for (int64_t s = 0; s < swaps; s++) {
        int64_t i = next_random() % (n - 1);
        int64_t t = perm[i];
        perm[i] = perm[i + 1];
        perm[i + 1] = t;
    }
    int64_t count = 0, inversions = 0;
    for (int64_t end = 0; end < n; end++) {
        for (int64_t k = 0; k < end; k++) inversions += perm[k] > perm[end];
        if (end == n - 1 || next_random() % 3 == 0) {
            requirements[count][0] = end;
            requirements[count][1] = inversions;
            count++;
        }
    }
    if (spoil) requirements[next_random() % count][1] += 1;
    return count;
}

int main(void) {
    static int64_t cases[CASES][N][2];
    int64_t counts[CASES];
    for (int t = 0; t < CASES; t++) counts[t] = draw(N, 400, t % 4 == 3, cases[t]);
    int64_t total = 0, check = 0;
    for (int round = 0; round < 12; round++) {
        for (int t = 0; t < CASES; t++) {
            int64_t ways = number_of_permutations(N, cases[t], counts[t]);
            total += ways;
            check = (check * 31 + ways) % 1000000007;
        }
    }
    printf("40 cases of n = 300, 12 rounds: ways sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}
