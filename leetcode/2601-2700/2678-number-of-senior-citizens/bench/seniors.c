// LeetCode #2678: Number of Senior Citizens -- benchmark. The ★ arm's
// count: the two age digits of each record read from its bytes, and the
// records over 60 counted. The same workload as seniors.kara; each record
// is a string of its own.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t count_seniors(char **details, int64_t n) {
    int64_t count = 0;
    for (int64_t i = 0; i < n; i++) {
        const char *b = details[i];
        int64_t age = (int64_t)(b[11] - '0') * 10 + (b[12] - '0');
        if (age > 60) {
            count++;
        }
    }
    return count;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

static int64_t place(int64_t *seed, int64_t n) {
    int64_t a = next_random(seed);
    int64_t b = next_random(seed);
    return (a * 32768 + b) % n;
}

static char *record(int64_t *seed, int64_t i, int64_t age) {
    char *s = malloc(16);
    int64_t phone = next_random(seed) % 100000;
    char gender = "MFO"[next_random(seed) % 3];
    snprintf(s, 16, "%05lld%05lld%c%02lld%02lld", (long long)phone, (long long)(i % 100000),
             gender, (long long)age, (long long)(i % 100));
    return s;
}

int main(void) {
    int64_t n = 200000;
    int64_t seed = 2678;
    char **details = malloc(n * sizeof(char *));
    for (int64_t i = 0; i < n; i++) {
        int64_t age = next_random(&seed) % 100;
        details[i] = record(&seed, i, age);
    }
    int64_t check = 0;
    for (int64_t pass = 0; pass < 200; pass++) {
        for (int j = 0; j < 1000; j++) {
            int64_t k = place(&seed, n);
            int64_t age = next_random(&seed) % 100;
            free(details[k]);
            details[k] = record(&seed, k, age);
        }
        check = (check * 1009 + count_seniors(details, n) + pass) % 1000000007;
    }
    printf("200 passes over 200000 records: checksum %lld\n", (long long)check);
    for (int64_t i = 0; i < n; i++) {
        free(details[i]);
    }
    free(details);
    return 0;
}
