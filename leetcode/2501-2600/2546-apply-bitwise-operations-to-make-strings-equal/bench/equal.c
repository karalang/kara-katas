// LeetCode #2546 bench, C: the ★ arm (possible exactly when both strings
// hold a 1 or neither does) over 1000 pairs of 1000-character strings,
// 1000 passes.
#include <stdint.h>
#include <stdio.h>
#include <string.h>

#define N 1000
#define LEN 1000

static int64_t seed = 2546;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

static void sparse(char *s) {
    int64_t one = next_random() % 4 == 0 ? -1 : next_random() % LEN;
    for (int64_t i = 0; i < LEN; i++) s[i] = i == one ? '1' : '0';
    s[LEN] = 0;
}

static int make_strings_equal(const char *s, const char *target) {
    return (strchr(s, '1') != NULL) == (strchr(target, '1') != NULL);
}

int main(void) {
    static char ss[N][LEN + 1], ts[N][LEN + 1];
    for (int i = 0; i < N; i++) {
        sparse(ss[i]);
        sparse(ts[i]);
    }
    int64_t check = 0;
    for (int64_t pass = 0; pass < 1000; pass++) {
        int64_t start = check % N;
        for (int64_t i = 0; i < N; i++) {
            int64_t k = (start + i) % N;
            int64_t a = make_strings_equal(ss[k], ts[k]) ? 1 : 0;
            check = (check * 31 + a + 100 + pass) % 1000000007;
        }
    }
    printf("1000 passes over 1000 pairs: checksum %lld\n", (long long)check);
    return 0;
}
