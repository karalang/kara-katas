// LeetCode #3037: Find Pattern in Infinite Stream II -- the bench twin of
// stream.kara: KMP on the bits as they come, the failure table built
// first and each bit read once.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

typedef struct {
    int64_t *bits;
    int64_t len;
    int64_t at;
} InfiniteStream;

static int64_t stream_next(InfiniteStream *s) {
    int64_t bit = s->bits[s->at % s->len];
    s->at++;
    return bit;
}

static int64_t find_pattern(InfiniteStream *stream, const int64_t *pattern, int64_t m) {
    int64_t *fail = calloc(m, sizeof(int64_t));
    int64_t k = 0;
    for (int64_t i = 1; i < m; i++) {
        while (k > 0 && pattern[i] != pattern[k])
            k = fail[k - 1];
        if (pattern[i] == pattern[k])
            k++;
        fail[i] = k;
    }
    int64_t matched = 0, read = 0;
    for (;;) {
        int64_t bit = stream_next(stream);
        read++;
        while (matched > 0 && bit != pattern[matched])
            matched = fail[matched - 1];
        if (bit == pattern[matched])
            matched++;
        if (matched == m) {
            free(fail);
            return read - m;
        }
    }
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    const int64_t count = 200, rounds = 15;
    int64_t seed = 3037;
    InfiniteStream *streams = malloc(count * sizeof(InfiniteStream));
    int64_t **patterns = malloc(count * sizeof(int64_t *));
    int64_t *lens = malloc(count * sizeof(int64_t));
    for (int64_t c = 0; c < count; c++) {
        int64_t n = 20000 + next_random(&seed) % 20000;
        int64_t *bits = malloc(n * sizeof(int64_t));
        for (int64_t i = 0; i < n; i++)
            bits[i] = next_random(&seed) % 8 < 7 ? 1 : 0;
        int64_t len = 1000 + next_random(&seed) % 9001;
        int64_t from = next_random(&seed) % n;
        patterns[c] = malloc(len * sizeof(int64_t));
        for (int64_t i = 0; i < len; i++)
            patterns[c][i] = bits[(from + i) % n];
        lens[c] = len;
        streams[c] = (InfiniteStream){bits, n, 0};
    }
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++)
        for (int64_t c = 0; c < count; c++) {
            streams[c].at = 0;
            check = (check * 31 + find_pattern(&streams[c], patterns[c], lens[c]) + round) % 1000000007;
        }
    printf("%lld streams of 20000 to 39999 bits, %lld rounds: checksum %lld\n", (long long)count, (long long)rounds, (long long)check);
    for (int64_t c = 0; c < count; c++) {
        free(streams[c].bits);
        free(patterns[c]);
    }
    free(streams);
    free(patterns);
    free(lens);
    return 0;
}
