// LeetCode #3031: Minimum Time to Revert Word to Initial State II -- the
// bench twin of time.kara: the prefix function, every border marked by
// following it down, and the first t whose rest after t * k letters is a
// border, or which leaves nothing.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static int64_t minimum_time_to_initial_state(const char *s, int64_t k) {
    int64_t n = (int64_t)strlen(s);
    int64_t *pi = calloc(n, sizeof(int64_t));
    for (int64_t i = 1; i < n; i++) {
        int64_t j = pi[i - 1];
        while (j > 0 && s[i] != s[j])
            j = pi[j - 1];
        if (s[i] == s[j])
            j++;
        pi[i] = j;
    }
    char *border = calloc(n + 1, 1);
    for (int64_t b = pi[n - 1]; b > 0; b = pi[b - 1])
        border[b] = 1;
    int64_t t = 1;
    while (t * k < n && !border[n - t * k])
        t++;
    free(pi);
    free(border);
    return t;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    const int64_t count = 10, n = 1000000, rounds = 3;
    int64_t seed = 3031;
    char *words = malloc(count * (n + 1));
    int64_t ks[10];
    for (int64_t c = 0; c < count; c++) {
        for (int64_t i = 0; i < n; i++)
            words[c * (n + 1) + i] = next_random(&seed) % 8 == 0 ? 'b' : 'a';
        words[c * (n + 1) + n] = '\0';
        ks[c] = 1 + next_random(&seed) % 10;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++)
        for (int64_t c = 0; c < count; c++)
            check = (check * 31 + minimum_time_to_initial_state(words + c * (n + 1), ks[c]) + round) % 1000000007;
    printf("%lld words of %lld letters, %lld rounds: checksum %lld\n", (long long)count, (long long)n, (long long)rounds, (long long)check);
    free(words);
    return 0;
}
