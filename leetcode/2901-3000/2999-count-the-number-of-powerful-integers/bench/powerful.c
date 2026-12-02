// LeetCode #2999: Count the Number of Powerful Integers -- the bench
// twin of powerful.kara: the count up to n, walking n's prefix digit by
// digit, taken at finish and at start - 1.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define COUNT 500000
#define ROUNDS 10

typedef struct {
    int64_t start, finish, limit;
    char s[17];
} Case;

static int64_t ipow(int64_t b, int e) {
    int64_t r = 1;
    while (e-- > 0) r *= b;
    return r;
}

static int64_t up_to(int64_t n, int64_t limit, const char *s) {
    char t[24];
    int tl = snprintf(t, sizeof t, "%lld", (long long)n);
    int sl = (int)strlen(s);
    if (tl < sl) return 0;
    int free_ = tl - sl;
    int64_t count = 0;
    for (int i = 0; i < free_; i++) {
        int64_t d = t[i] - '0';
        int rest = free_ - i - 1;
        if (d > limit) return count + ipow(limit + 1, rest + 1);
        count += d * ipow(limit + 1, rest);
    }
    if (strcmp(t + free_, s) >= 0) count += 1;
    return count;
}

static int64_t number_of_powerful_int(int64_t start, int64_t finish, int64_t limit, const char *s) {
    return up_to(finish, limit, s) - up_to(start - 1, limit, s);
}

static int64_t seed = 2999;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t some_number(int64_t most) {
    int64_t len = 1 + next_random() % most;
    int64_t x = 1 + next_random() % 9;
    for (int64_t i = 1; i < len; i++) x = x * 10 + next_random() % 10;
    return x;
}

int main(void) {
    Case *cases = malloc(sizeof(Case) * COUNT);
    for (int c = 0; c < COUNT; c++) {
        int64_t finish = some_number(15);
        int64_t start = 1 + some_number(15) % finish;
        int64_t limit = 1 + next_random() % 9;
        char buf[24];
        int fl = snprintf(buf, sizeof buf, "%lld", (long long)finish);
        int64_t len = 1 + next_random() % fl;
        cases[c].start = start;
        cases[c].finish = finish;
        cases[c].limit = limit;
        cases[c].s[0] = (char)('0' + 1 + next_random() % limit);
        for (int64_t i = 1; i < len; i++) cases[c].s[i] = (char)('0' + next_random() % (limit + 1));
        cases[c].s[len] = 0;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < ROUNDS; round++) {
        for (int c = 0; c < COUNT; c++) {
            Case *k = &cases[c];
            check = (check * 31 + number_of_powerful_int(k->start, k->finish, k->limit, k->s) % 1000000007 + round) % 1000000007;
        }
    }
    printf("%d cases, %d rounds: checksum %lld\n", COUNT, ROUNDS, (long long)check);
    free(cases);
    return 0;
}
