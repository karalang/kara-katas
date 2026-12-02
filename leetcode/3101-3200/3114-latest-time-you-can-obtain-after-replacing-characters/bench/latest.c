// LeetCode #3114 bench -- the ★ arm: each '?' takes the largest digit
// that still leaves a valid time, left to right.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static void find_latest_time(const char *s, char *t) {
    memcpy(t, s, 6);
    if (t[0] == '?') t[0] = (t[1] == '?' || t[1] <= '1') ? '1' : '0';
    if (t[1] == '?') t[1] = t[0] == '1' ? '1' : '9';
    if (t[3] == '?') t[3] = '5';
    if (t[4] == '?') t[4] = '9';
}

static long long minutes(const char *t) {
    return ((t[0] - '0') * 10 + (t[1] - '0')) * 60 + (t[3] - '0') * 10 + (t[4] - '0');
}

static long long seed = 3114;
static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const long count = 1500000;
    // a random valid time, each digit hidden behind '?' by a coin toss
    char *cases = malloc(6 * count);
    for (long i = 0; i < count; i++) {
        long long total = next_random() % 720;
        char time[6];
        snprintf(time, sizeof time, "%02lld:%02lld", total / 60, total % 60);
        char *hidden = cases + 6 * i;
        for (int k = 0; k < 6; k++) hidden[k] = (time[k] != ':' && time[k] != 0 && next_random() % 2 == 0) ? '?' : time[k];
    }
    long long check = 0;
    char t[6];
    for (long i = 0; i < count; i++) {
        find_latest_time(cases + 6 * i, t);
        check = (check * 31 + minutes(t)) % 1000000007;
    }
    printf("%ld patterns: checksum %lld\n", count, check);
    free(cases);
    return 0;
}
