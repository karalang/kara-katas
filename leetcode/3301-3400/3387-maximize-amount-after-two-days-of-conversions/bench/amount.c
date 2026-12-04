// LeetCode #3387 bench -- mirrors amount.kara: each day's pairs a graph
// both ways, a breadth-first walk from the starting currency finding how
// much of each currency one unit buys, the names found in a hash table of
// its own (open addressing); the answer the most any currency carries
// over, first[c] / second[c], and 1 with no conversion at all.
#include <math.h>
#include <stdint.h>
#include <stdio.h>
#include <string.h>

enum { SLOTS = 64, MAXN = 24 };

typedef struct {
    const char *key[SLOTS];
    int id[SLOTS];
    int count;
    const char *name[MAXN];
} Names;

static uint64_t hash(const char *s) {
    uint64_t h = 1469598103934665603ull;
    for (; *s; s++) h = (h ^ (unsigned char)*s) * 1099511628211ull;
    return h;
}

static int lookup(Names *t, const char *s, int add) {
    uint64_t i = hash(s) & (SLOTS - 1);
    while (t->key[i] && strcmp(t->key[i], s) != 0) i = (i + 1) & (SLOTS - 1);
    if (t->key[i]) return t->id[i];
    if (!add) return -1;
    t->key[i] = s;
    t->id[i] = t->count;
    t->name[t->count] = s;
    return t->count++;
}

typedef struct { int to; double rate; } Edge;

// the amount of each currency one unit of the start buys, NAN where none
static void reach(const char *start, const char *pairs[][2], const double *rates, int n, Names *t, double *amount) {
    memset(t, 0, sizeof *t);
    Edge near[MAXN][MAXN];
    int degree[MAXN] = {0};
    int s = lookup(t, start, 1);
    for (int i = 0; i < n; i++) {
        int a = lookup(t, pairs[i][0], 1), b = lookup(t, pairs[i][1], 1);
        near[a][degree[a]++] = (Edge){b, rates[i]};
        near[b][degree[b]++] = (Edge){a, 1.0 / rates[i]};
    }
    for (int i = 0; i < t->count; i++) amount[i] = NAN;
    amount[s] = 1.0;
    int queue[MAXN], head = 0, tail = 0;
    queue[tail++] = s;
    while (head < tail) {
        int at = queue[head++];
        double here = amount[at];
        for (int k = 0; k < degree[at]; k++) {
            int to = near[at][k].to;
            if (isnan(amount[to])) {
                amount[to] = here * near[at][k].rate;
                queue[tail++] = to;
            }
        }
    }
}

static double max_amount(const char *initial, const char *pairs1[][2], const double *rates1, const char *pairs2[][2], const double *rates2, int n) {
    Names t1, t2;
    double first[MAXN], second[MAXN];
    reach(initial, pairs1, rates1, n, &t1, first);
    reach(initial, pairs2, rates2, n, &t2, second);
    double best = 1.0;
    for (int c = 0; c < t1.count; c++) {
        if (isnan(first[c])) continue;
        int d = lookup(&t2, t1.name[c], 0);
        if (d >= 0 && !isnan(second[d]) && first[c] / second[d] > best) best = first[c] / second[d];
    }
    return best;
}

// ---- the bench --------------------------------------------------------

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static const char *NAMES[12] = {"EUR", "USD", "JPY", "GBP", "CHF", "NGN", "INR", "CAD", "AUD", "SEK", "NOK", "MXN"};

static void forest(int64_t *seed, int n, const char *pairs[][2], double *rates) {
    const char *names[12];
    memcpy(names, NAMES, sizeof names);
    for (int i = 11; i > 0; i--) {
        int j = (int)(next_random(seed) % (i + 1));
        const char *x = names[i];
        names[i] = names[j];
        names[j] = x;
    }
    for (int k = 0; k < n; k++) {
        const char *child = names[k + 1];
        const char *parent = names[next_random(seed) % (k + 1)];
        if (next_random(seed) % 2 == 0) {
            pairs[k][0] = parent;
            pairs[k][1] = child;
        } else {
            pairs[k][0] = child;
            pairs[k][1] = parent;
        }
        rates[k] = 1.0 + (double)(next_random(seed) % 5) * 0.25;
    }
}

int main(void) {
    // 100 pairs of days of 10 pairs each, the constraints' most, over 12
    // currencies, rates from 1.0 to 2.0 in steps of 0.25, drawn once; then
    // 450000 rounds, the r-th setting one first-day rate anew and asking
    // again
    int64_t seed = 3387;
    static const char *pairs1[100][10][2], *pairs2[100][10][2];
    static double rates1[100][10], rates2[100][10];
    for (int d = 0; d < 100; d++) {
        forest(&seed, 10, pairs1[d], rates1[d]);
        forest(&seed, 10, pairs2[d], rates2[d]);
    }
    int64_t total = 0, check = 0;
    for (int64_t r = 0; r < 450000; r++) {
        int d = (int)(r % 100);
        rates1[d][r * 7 % 10] = 1.0 + (double)(next_random(&seed) % 5) * 0.25;
        // at least 1000.5, so the cast is the floor
        int64_t got = (int64_t)(max_amount("EUR", pairs1[d], rates1[d], pairs2[d], rates2[d], 10) * 1000.0 + 0.5);
        total += got;
        check = (check * 31 + got) % 1000000007;
    }
    printf("450000 rounds over 100 pairs of days: sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}
