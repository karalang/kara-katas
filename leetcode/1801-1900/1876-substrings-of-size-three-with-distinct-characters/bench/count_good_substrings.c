// LeetCode #1876: Substrings of Size Three with Distinct Characters -- the
// bench in C: the same ★ algorithm and workload as count_good_substrings.kara.
#include <stdint.h>
#include <stdio.h>

static int64_t seed = 1876;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t count_good_substrings(const char *s, int n) {
    int64_t good = 0;
    for (int i = 0; i + 2 < n; i++) {
        char a = s[i], b = s[i + 1], c = s[i + 2];
        if (a != b && b != c && a != c) good++;
    }
    return good;
}

int main(void) {
    static char strings[1000][100];
    for (int k = 0; k < 1000; k++) {
        int64_t letters = 2 + next_random() % 25;
        for (int i = 0; i < 100; i++) strings[k][i] = (char)('a' + next_random() % letters);
    }
    int64_t check = 0;
    for (int64_t call = 0; call < 1000000; call++) {
        int64_t good = count_good_substrings(strings[(check * 7 + call) % 1000], 100);
        check = (check * 31 + good + 1) % 1000000007;
    }
    printf("1000000 calls: checksum %lld\n", (long long)check);
    return 0;
}
