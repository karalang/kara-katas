// LeetCode #3008: Find Beautiful Indices in the Given Array II -- the
// bench twin of indices.kara: the places where a and b start by
// Knuth-Morris-Pratt, then one pointer into b's places walked forward
// with the a places.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int64_t seed = 3008;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

// the starts of p in s, written to found; returns how many
static int64_t kmp_starts(const unsigned char *s, int64_t n, const unsigned char *p, int64_t m, int64_t *found) {
    int64_t *fail = malloc(sizeof *fail * m);
    int64_t q = 0, count = 0;
    fail[0] = 0;
    for (int64_t i = 1; i < m; i++) {
        while (q > 0 && p[i] != p[q]) {
            q = fail[q - 1];
        }
        if (p[i] == p[q]) {
            q++;
        }
        fail[i] = q;
    }
    q = 0;
    for (int64_t i = 0; i < n; i++) {
        while (q > 0 && s[i] != p[q]) {
            q = fail[q - 1];
        }
        if (s[i] == p[q]) {
            q++;
        }
        if (q == m) {
            found[count++] = i + 1 - m;
            q = fail[q - 1];
        }
    }
    free(fail);
    return count;
}

// the beautiful indices written to answer; returns how many
static int64_t beautiful_indices(const unsigned char *s, int64_t n, const unsigned char *a, int64_t la,
                                 const unsigned char *b, int64_t lb, int64_t k, int64_t *answer) {
    int64_t *at_a = malloc(sizeof *at_a * (n + 1));
    int64_t *at_b = malloc(sizeof *at_b * (n + 1));
    int64_t na = kmp_starts(s, n, a, la, at_a);
    int64_t nb = kmp_starts(s, n, b, lb, at_b);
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
    const int64_t count = 10, n = 500000, rounds = 12;
    unsigned char *strings = malloc((size_t)(count * n));
    unsigned char *as[10], *bs[10];
    int64_t la[10], lb[10], ks[10];
    for (int64_t c = 0; c < count; c++) {
        int64_t letters = 2 + next_random() % 2;
        for (int64_t i = 0; i < n; i++) {
            strings[c * n + i] = (unsigned char)('a' + next_random() % letters);
        }
        la[c] = 1 + next_random() % 20;
        int64_t at = next_random() % (n - la[c]);
        as[c] = malloc((size_t)la[c]);
        memcpy(as[c], strings + c * n + at, (size_t)la[c]);
        lb[c] = 1 + next_random() % 20;
        int64_t bt = next_random() % (n - lb[c]);
        bs[c] = malloc((size_t)lb[c]);
        memcpy(bs[c], strings + c * n + bt, (size_t)lb[c]);
        ks[c] = 1 + next_random() % 100000;
    }
    int64_t *answer = malloc(sizeof *answer * n);
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++) {
        for (int64_t c = 0; c < count; c++) {
            int64_t found = beautiful_indices(strings + c * n, n, as[c], la[c], bs[c], lb[c], ks[c], answer);
            int64_t last = found > 0 ? answer[found - 1] : -1;
            check = (check * 31 + found + last + round) % 1000000007;
        }
    }
    printf("%lld strings of %lld letters, %lld rounds: checksum %lld\n", (long long)count, (long long)n, (long long)rounds, (long long)check);
    for (int64_t c = 0; c < count; c++) {
        free(as[c]);
        free(bs[c]);
    }
    free(strings);
    free(answer);
    return 0;
}
