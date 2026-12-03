// LeetCode #3228 -- to take the most operations, move the leftmost
// movable 1 first, so every 1 stops at each block of 0s on its way to
// the end: a 1 costs one operation per block of 0s to its right. Read
// left to right, each block of 0s that starts just after a 1 is crossed
// by every 1 seen so far. O(n)
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t max_operations(const char *s) {
    int64_t ones = 0, total = 0;
    char previous = '0';
    for (; *s; s++) {
        if (*s == '1') ones++;
        else if (previous == '1') total += ones;
        previous = *s;
    }
    return total;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    int64_t seed = 3228;
    char *strings[20];
    for (int r = 0; r < 20; r++) {
        int64_t one_in = 2 + next_random(&seed) % 5;
        char *s = malloc(100001);
        for (int i = 0; i < 100000; i++) s[i] = next_random(&seed) % one_in == 0 ? '1' : '0';
        s[100000] = 0;
        strings[r] = s;
    }
    int64_t total = 0, check = 0;
    for (int round = 0; round < 40; round++) {
        for (int r = 0; r < 20; r++) {
            int64_t moves = max_operations(strings[r]);
            total += moves;
            check = (check * 31 + moves) % 1000000007;
        }
    }
    printf("20 strings of 100000 digits, 40 rounds: operation sum %lld, checksum %lld\n", (long long)total, (long long)check);
    for (int r = 0; r < 20; r++) free(strings[r]);
    return 0;
}
