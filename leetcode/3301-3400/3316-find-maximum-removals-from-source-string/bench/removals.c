// LeetCode #3316 -- the bench, in C, the same as removals.kara: one row
// over the pattern, best[j] the most targets removed from the letters
// read so far while they still hold the first j letters of the
// pattern; a letter is skipped, and removed if it is a target, or used
// for the next letter of the pattern, j running down.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int64_t max_removals(const char *s, int64_t n, const char *p, int64_t m, const int64_t *targets, int64_t t) {
    char *target = calloc((size_t)n, 1);
    for (int64_t k = 0; k < t; k++) target[targets[k]] = 1;
    const int64_t none = -1;
    int64_t *best = malloc((size_t)(m + 1) * sizeof(int64_t));
    for (int64_t j = 0; j <= m; j++) best[j] = none;
    best[0] = 0;
    for (int64_t i = 0; i < n; i++) {
        int64_t gain = target[i] ? 1 : 0;
        for (int64_t j = m; j >= 0; j--) {
            int64_t value = none;
            if (best[j] != none) value = best[j] + gain;
            if (j > 0 && s[i] == p[j - 1] && best[j - 1] != none && best[j - 1] > value) value = best[j - 1];
            best[j] = value;
        }
    }
    int64_t answer = best[m];
    free(target);
    free(best);
    return answer;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

typedef struct {
    char *source, *pattern;
    int64_t n, m, t;
    int64_t *targets;
} Case;

static Case case_of(int64_t n, int64_t m, int64_t letters, int64_t percent, int64_t *seed) {
    Case c;
    c.n = n;
    c.m = m;
    c.source = malloc((size_t)n + 1);
    for (int64_t i = 0; i < n; i++) c.source[i] = (char)('a' + next_random(seed) % letters);
    c.source[n] = 0;
    char *kept = calloc((size_t)n, 1);
    int64_t chosen = 0;
    while (chosen < m) {
        int64_t i = next_random(seed) % n;
        if (!kept[i]) {
            kept[i] = 1;
            chosen++;
        }
    }
    c.pattern = malloc((size_t)m + 1);
    int64_t len = 0;
    for (int64_t i = 0; i < n; i++) {
        if (kept[i]) c.pattern[len++] = c.source[i];
    }
    c.pattern[len] = 0;
    c.targets = malloc((size_t)n * sizeof(int64_t));
    c.t = 0;
    for (int64_t i = 0; i < n; i++) {
        if (next_random(seed) % 100 < percent) c.targets[c.t++] = i;
    }
    free(kept);
    return c;
}

int main(void) {
    // 30 sources of 3000 letters, the constraints' most, from the first 4,
    // each with a pattern of 400 of its letters and each place a target
    // with chance 1 in 2, all drawn before any is answered
    int64_t seed = 3316;
    Case cases[30];
    for (int k = 0; k < 30; k++) cases[k] = case_of(3000, 400, 4, 50, &seed);
    int64_t total = 0, check = 0;
    for (int k = 0; k < 30; k++) {
        int64_t answer = max_removals(cases[k].source, cases[k].n, cases[k].pattern, cases[k].m, cases[k].targets, cases[k].t);
        total += answer;
        check = (check * 31 + answer + 1) % 1000000007;
        free(cases[k].source);
        free(cases[k].pattern);
        free(cases[k].targets);
    }
    printf("30 sources of 3000 letters: sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}
