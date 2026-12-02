// LeetCode #1915: Number of Wonderful Substrings --
// the bench in C: the ★ arm over 300 calls, as wonderful_substrings.kara.
#include <stdint.h>
#include <stdio.h>
#include <string.h>

static int64_t wonderful_substrings(const char *word) {
    int64_t seen[1024];
    memset(seen, 0, sizeof seen);
    seen[0] = 1;
    int mask = 0;
    int64_t total = 0;
    for (const char *c = word; *c; c++) {
        mask ^= 1 << (*c - 'a');
        total += seen[mask];
        for (int bit = 0; bit < 10; bit++) total += seen[mask ^ (1 << bit)];
        seen[mask]++;
    }
    return total;
}

static int64_t seed = 1915;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static char words[20][100001];

int main(void) {
    for (int w = 0; w < 20; w++) {
        for (int k = 0; k < 100000; k++) words[w][k] = (char)('a' + next_random() % 10);
        words[w][100000] = 0;
    }
    int64_t check = 0;
    for (int64_t i = 0; i < 300; i++) {
        int64_t count = wonderful_substrings(words[(check + i) % 20]);
        check = (check * 31 + count) % 1000000007;
    }
    printf("300 calls: checksum %lld\n", (long long)check);
    return 0;
}
