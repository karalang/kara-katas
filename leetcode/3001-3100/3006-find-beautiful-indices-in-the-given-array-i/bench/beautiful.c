// LeetCode #3006: Find Beautiful Indices in the Given Array I -- the bench
// twin of beautiful.kara: every place where a starts and where b starts,
// found by comparing the slice there, then one pointer into b's places
// walked forward with the a places.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int64_t seed = 3006;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

// the starts of p in s, written to found; returns how many
static int64_t starts(const char *s, int64_t n, const char *p, int64_t m, int64_t *found) {
    int64_t count = 0;
    if (m > n) {
        return 0;
    }
    for (int64_t i = 0; i < n - m + 1; i++) {
        if (memcmp(s + i, p, (size_t)m) == 0) {
            found[count++] = i;
        }
    }
    return count;
}

// the beautiful indices written to answer; returns how many
static int64_t beautiful_indices(const char *s, int64_t n, const char *a, int64_t la, const char *b, int64_t lb,
                                 int64_t k, int64_t *answer) {
    int64_t *at_a = malloc(sizeof *at_a * (n + 1));
    int64_t *at_b = malloc(sizeof *at_b * (n + 1));
    int64_t na = starts(s, n, a, la, at_a);
    int64_t nb = starts(s, n, b, lb, at_b);
    int64_t count = 0, j = 0;
    for (int64_t t = 0; t < na; t++) {
        int64_t i = at_a[t];
        while (j < nb && at_b[j] < i - k) {
            j++;
        }
        if (j < nb && at_b[j] <= i + k) {
            answer[count++] = i;
        }
    }
    free(at_a);
    free(at_b);
    return count;
}

int main(void) {
    const int64_t count = 20, n = 100000, rounds = 50;
    char *strings = malloc((size_t)(count * n));
    int64_t at[20], la[20], bt[20], lb[20], ks[20];
    for (int64_t c = 0; c < count; c++) {
        int64_t letters = 2 + next_random() % 2;
        for (int64_t i = 0; i < n; i++) {
            strings[c * n + i] = (char)('a' + next_random() % letters);
        }
        la[c] = 1 + next_random() % 10;
        at[c] = next_random() % (n - la[c]);
        lb[c] = 1 + next_random() % 10;
        bt[c] = next_random() % (n - lb[c]);
        ks[c] = 1 + next_random() % 1000;
    }
    int64_t *answer = malloc(sizeof *answer * n);
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++) {
        for (int64_t c = 0; c < count; c++) {
            const char *s = strings + c * n;
            int64_t found = beautiful_indices(s, n, s + at[c], la[c], s + bt[c], lb[c], ks[c], answer);
            int64_t last = found > 0 ? answer[found - 1] : -1;
            check = (check * 31 + found + last + round) % 1000000007;
        }
    }
    printf("%lld strings of %lld letters, %lld rounds: checksum %lld\n", (long long)count, (long long)n, (long long)rounds, (long long)check);
    free(strings);
    free(answer);
    return 0;
}
