// LeetCode #1980 bench: ten lists of 16 different strings of 16 random
// bits drawn once; then 5 * 10^6 calls of the ★ arm, each on the list the
// checksum so far picks, the answer read as a number into the checksum.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

// Cantor's diagonal: the answer's `i`-th bit is the opposite of the `i`-th
// string's `i`-th bit, so it differs from every string in one place at
// least; the answer is `malloc`'d, and the caller frees it
static char *find_different_binary_string(char **nums, int n) {
    char *answer = malloc(n + 1);
    for (int i = 0; i < n; i++) answer[i] = nums[i][i] == '0' ? '1' : '0';
    answer[n] = 0;
    return answer;
}

static int64_t seed = 1980;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    static char store[10][16][17];
    char *lists[10][16];
    for (int k = 0; k < 10; k++) {
        int m = 0;
        while (m < 16) {
            char s[17];
            for (int i = 0; i < 16; i++) s[i] = next_random() % 2 == 1 ? '1' : '0';
            s[16] = 0;
            int seen = 0;
            for (int j = 0; j < m; j++)
                if (strcmp(store[k][j], s) == 0) seen = 1;
            if (!seen) {
                memcpy(store[k][m], s, 17);
                lists[k][m] = store[k][m];
                m++;
            }
        }
    }
    int64_t check = 0;
    for (int c = 0; c < 5000000; c++) {
        char *answer = find_different_binary_string(lists[check % 10], 16);
        int64_t value = 0;
        for (char *p = answer; *p; p++) value = value * 2 + (*p - '0');
        free(answer);
        check = (check * 31 + value) % 1000000007;
    }
    printf("5000000 calls: checksum %lld\n", (long long)check);
    return 0;
}
