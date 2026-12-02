// LeetCode #2977: Minimum Cost to Convert String II -- the bench twin of
// convert.kara: the rules' words numbered in a hash table (FNV-1a, open
// addressing), Floyd-Warshall between them, and a DP over the source's
// prefixes.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define COUNT 1000
#define N 1000
#define RULES 100
#define WIDE 4
#define ROUNDS 3
#define CAP 512

typedef struct {
    const char *at;
    int len;
    int id;
} entry;

static entry table[CAP];

static uint64_t fnv(const char *p, int len) {
    uint64_t h = 1469598103934665603ull;
    for (int i = 0; i < len; i++) h = (h ^ (unsigned char)p[i]) * 1099511628211ull;
    return h;
}

static int lookup(const char *p, int len) {
    size_t i = fnv(p, len) & (CAP - 1);
    while (table[i].at) {
        if (table[i].len == len && memcmp(table[i].at, p, len) == 0) return table[i].id;
        i = (i + 1) & (CAP - 1);
    }
    return -1;
}

static int intern(const char *p, int len, int next) {
    size_t i = fnv(p, len) & (CAP - 1);
    while (table[i].at) {
        if (table[i].len == len && memcmp(table[i].at, p, len) == 0) return table[i].id;
        i = (i + 1) & (CAP - 1);
    }
    table[i].at = p;
    table[i].len = len;
    table[i].id = next;
    return next;
}

static int cmp_int(const void *a, const void *b) { return *(const int *)a - *(const int *)b; }

typedef struct {
    char source[N + 1], target[N + 1];
    char original[RULES][WIDE + 1], changed[RULES][WIDE + 1];
    int64_t cost[RULES];
} tcase;

static int64_t minimum_cost(const tcase *c) {
    const int64_t far = INT64_MAX / 4;
    memset(table, 0, sizeof table);
    int w = 0;
    int ox[RULES], cy[RULES];
    for (int r = 0; r < RULES; r++) {
        int k = intern(c->original[r], strlen(c->original[r]), w);
        if (k == w) w++;
        ox[r] = k;
    }
    for (int r = 0; r < RULES; r++) {
        int k = intern(c->changed[r], strlen(c->changed[r]), w);
        if (k == w) w++;
        cy[r] = k;
    }
    int64_t *dist = malloc((size_t)w * w * sizeof(int64_t));
    for (int x = 0; x < w; x++)
        for (int y = 0; y < w; y++) dist[x * w + y] = x == y ? 0 : far;
    for (int r = 0; r < RULES; r++)
        if (c->cost[r] < dist[ox[r] * w + cy[r]]) dist[ox[r] * w + cy[r]] = c->cost[r];
    for (int k = 0; k < w; k++)
        for (int x = 0; x < w; x++)
            for (int y = 0; y < w; y++)
                if (dist[x * w + k] + dist[k * w + y] < dist[x * w + y]) dist[x * w + y] = dist[x * w + k] + dist[k * w + y];
    int lengths[RULES], nl = 0;
    for (int r = 0; r < RULES; r++) lengths[nl++] = strlen(c->original[r]);
    qsort(lengths, nl, sizeof(int), cmp_int);
    int out = 0;
    for (int i = 0; i < nl; i++)
        if (out == 0 || lengths[out - 1] != lengths[i]) lengths[out++] = lengths[i];
    nl = out;
    int64_t best[N + 1];
    for (int i = 0; i <= N; i++) best[i] = far;
    best[0] = 0;
    for (int i = 0; i < N; i++) {
        if (best[i] == far) continue;
        if (c->source[i] == c->target[i] && best[i] < best[i + 1]) best[i + 1] = best[i];
        for (int q = 0; q < nl; q++) {
            int len = lengths[q];
            if (i + len > N) break;
            int x = lookup(c->source + i, len), y = lookup(c->target + i, len);
            if (x >= 0 && y >= 0) {
                int64_t step = dist[x * w + y];
                if (step < far && best[i] + step < best[i + len]) best[i + len] = best[i] + step;
            }
        }
    }
    free(dist);
    return best[N] == far ? -1 : best[N];
}

static int64_t seed = 2977;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static void word(char *out, int len, int alphabet) {
    for (int i = 0; i < len; i++) out[i] = 'a' + next_random() % alphabet;
    out[len] = 0;
}

static tcase cases[COUNT];

int main(void) {
    for (int k = 0; k < COUNT; k++) {
        tcase *c = &cases[k];
        int r = 0;
        while (r < RULES) {
            int len = 1 + next_random() % WIDE;
            word(c->original[r], len, 2);
            word(c->changed[r], len, 2);
            if (strcmp(c->original[r], c->changed[r]) != 0) {
                int64_t hi = next_random() * 32768;
                c->cost[r] = 1 + (hi + next_random()) % 1000000;
                r++;
            }
        }
        word(c->source, N, 2);
        int at = 0;
        while (at < N) {
            int len = 1 + next_random() % WIDE;
            if (len > N - at) len = N - at;
            if (next_random() % 2 == 0) {
                memcpy(c->target + at, c->source + at, len);
            } else {
                word(c->target + at, len, 2);
            }
            at += len;
        }
        c->target[N] = 0;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++)
        for (int k = 0; k < COUNT; k++)
            check = (check * 31 + minimum_cost(&cases[k]) % 1000000007 + round) % 1000000007;
    printf("%d cases of %d letters and %d rules, %d rounds: checksum %lld\n", COUNT, N, RULES, ROUNDS, (long long)check);
    return 0;
}
