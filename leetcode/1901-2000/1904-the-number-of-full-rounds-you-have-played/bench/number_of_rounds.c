// LeetCode #1904: The Number of Full Rounds You Have Played --
// the bench in C: the ★ arm over 20000000 calls, as number_of_rounds.kara.
// Each time is split at its ':' and each side parsed with strtol.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static long minutes(const char *t) {
    const char *colon = strchr(t, ':');
    char h[8];
    size_t n = (size_t)(colon - t);
    memcpy(h, t, n);
    h[n] = 0;
    return strtol(h, NULL, 10) * 60 + strtol(colon + 1, NULL, 10);
}

static long number_of_rounds(const char *login_time, const char *logout_time) {
    long start = minutes(login_time);
    long end = minutes(logout_time);
    if (end < start) end += 24 * 60;
    long r = end / 15 - (start + 14) / 15;
    return r > 0 ? r : 0;
}

int main(void) {
    static char times[1440][6];
    for (int m = 0; m < 1440; m++) snprintf(times[m], 6, "%02d:%02d", m / 60, m % 60);
    long check = 0;
    for (long i = 0; i < 20000000; i++) {
        long a = (check + i) % 1440;
        long b = (a + 1 + (check / 7 + i * 13) % 1439) % 1440;
        check = (check * 31 + number_of_rounds(times[a], times[b])) % 1000000007;
    }
    printf("20000000 calls: checksum %ld\n", check);
    return 0;
}
