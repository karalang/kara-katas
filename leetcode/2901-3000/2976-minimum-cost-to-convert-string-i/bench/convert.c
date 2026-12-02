// LeetCode #2976: Minimum Cost to Convert String I -- the bench twin of
// convert.kara: Floyd-Warshall on the 26 letters, then the cheapest
// change summed over the places where the words differ.
#include <stdint.h>
#include <stdio.h>

#define COUNT 100
#define N 100000
#define RULES 2000
#define ROUNDS 3

static int64_t minimum_cost(const char *source, const char *target, int n, const char *original, const char *changed, const int64_t *cost, int rules) {
    const int64_t far = INT64_MAX / 4;
    int64_t dist[26][26];
    for (int x = 0; x < 26; x++)
        for (int y = 0; y < 26; y++) dist[x][y] = x == y ? 0 : far;
    for (int i = 0; i < rules; i++) {
        int from = original[i] - 'a', to = changed[i] - 'a';
        if (cost[i] < dist[from][to]) dist[from][to] = cost[i];
    }
    for (int k = 0; k < 26; k++)
        for (int x = 0; x < 26; x++)
            for (int y = 0; y < 26; y++)
                if (dist[x][k] + dist[k][y] < dist[x][y]) dist[x][y] = dist[x][k] + dist[k][y];
    int64_t total = 0;
    for (int p = 0; p < n; p++) {
        int64_t step = dist[source[p] - 'a'][target[p] - 'a'];
        if (step == far) return -1;
        total += step;
    }
    return total;
}

static int64_t seed = 2976;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static char sources[COUNT][N], targets[COUNT][N], originals[COUNT][RULES], changeds[COUNT][RULES];
static int64_t costs[COUNT][RULES];

int main(void) {
    for (int c = 0; c < COUNT; c++) {
        for (int i = 0; i < N; i++) sources[c][i] = 'a' + next_random() % 26;
        for (int i = 0; i < N; i++) targets[c][i] = 'a' + next_random() % 26;
        for (int r = 0; r < RULES; r++) {
            int64_t from = next_random() % 26;
            int64_t to = (from + 1 + next_random() % 25) % 26;
            originals[c][r] = 'a' + from;
            changeds[c][r] = 'a' + to;
            int64_t wide = next_random() * 32768;
            costs[c][r] = 1 + (wide + next_random()) % 1000000;
        }
    }
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++)
            check = (check * 31 + minimum_cost(sources[c], targets[c], N, originals[c], changeds[c], costs[c], RULES) % 1000000007 + round) % 1000000007;
    printf("%d cases of %d letters and %d rules, %d rounds: checksum %lld\n", COUNT, N, RULES, ROUNDS, (long long)check);
    return 0;
}
