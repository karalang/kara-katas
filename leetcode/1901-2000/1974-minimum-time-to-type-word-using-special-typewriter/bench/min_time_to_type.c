// LeetCode #1974 bench: 100 words of 100 random letters drawn once; then
// 1.5 * 10^6 calls of the ★ arm, each on the word the checksum so far picks.

#include <stdio.h>
#include <stdlib.h>

static long long min_time_to_type(const char *word) {
    // the pointer turned the shorter way round the circle from each letter
    // to the next, starting at `a`, and one second to type each letter
    long long at = 'a';
    long long seconds = 0;
    for (const char *p = word; *p; p++) {
        long long d = llabs(*p - at);
        seconds += (d < 26 - d ? d : 26 - d) + 1;
        at = *p;
    }
    return seconds;
}

static long long seed = 1974;

static long long next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    static char words[100][101];
    for (int k = 0; k < 100; k++) {
        for (int i = 0; i < 100; i++) words[k][i] = 'a' + next_random() % 26;
        words[k][100] = 0;
    }
    long long check = 0;
    for (int r = 0; r < 1500000; r++) {
        check = (check * 31 + min_time_to_type(words[check % 100])) % 1000000007;
    }
    printf("1500000 calls: checksum %lld\n", check);
    return 0;
}
