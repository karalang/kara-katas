// LeetCode #1871: Jump Game VII -- the bench in C: the same ★ algorithm
// and workload as can_reach.kara.
#include <stdbool.h>
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t seed = 1871;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static bool can_reach(const char *s, int64_t n, int64_t min_jump, int64_t max_jump) {
    bool *reach = calloc(n, sizeof(bool));
    reach[0] = true;
    int64_t open = 0;
    for (int64_t i = 1; i < n; i++) {
        if (i >= min_jump && reach[i - min_jump]) open++;
        if (i > max_jump && reach[i - max_jump - 1]) open--;
        reach[i] = open > 0 && s[i] == '0';
    }
    bool yes = reach[n - 1];
    free(reach);
    return yes;
}

int main(void) {
    static char strings[200][10000];
    for (int k = 0; k < 200; k++) {
        int64_t lean = 5 + next_random() % 5;
        strings[k][0] = '0';
        for (int i = 1; i < 10000; i++) strings[k][i] = next_random() % 10 < lean ? '0' : '1';
    }
    int64_t check = 0;
    for (int64_t call = 0; call < 10000; call++) {
        int64_t r = check * 7 + call;
        int64_t min_jump = 1 + r % 5;
        int64_t max_jump = min_jump + r / 5 % 10;
        bool yes = can_reach(strings[r % 200], 10000, min_jump, max_jump);
        check = (check * 31 + (yes ? 2 : 1)) % 1000000007;
    }
    printf("10000 calls: checksum %lld\n", (long long)check);
    return 0;
}
