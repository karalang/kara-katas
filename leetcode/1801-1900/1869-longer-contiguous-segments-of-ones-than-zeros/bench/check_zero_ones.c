// LeetCode #1869: Longer Contiguous Segments of Ones than Zeros -- the bench
// in C: the same ★ algorithm and workload as check_zero_ones.kara.
#include <stdint.h>
#include <stdio.h>

static int64_t seed = 1869;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int check_zero_ones(const char *s, int n) {
    int64_t longest[2] = {0, 0};
    int64_t run = 0;
    char last = ' ';
    for (int i = 0; i < n; i++) {
        char c = s[i];
        run = c == last ? run + 1 : 1;
        last = c;
        int digit = c == '1' ? 1 : 0;
        if (run > longest[digit]) longest[digit] = run;
    }
    return longest[1] > longest[0];
}

int main(void) {
    static char strings[1000][100];
    for (int k = 0; k < 1000; k++) {
        int64_t lean = 1 + next_random() % 9;
        for (int i = 0; i < 100; i++) strings[k][i] = next_random() % 10 < lean ? '1' : '0';
    }
    int64_t check = 0;
    for (int64_t call = 0; call < 1000000; call++) {
        int yes = check_zero_ones(strings[(check * 7 + call) % 1000], 100);
        check = (check * 31 + (yes ? 2 : 1)) % 1000000007;
    }
    printf("1000000 calls: checksum %lld\n", (long long)check);
    return 0;
}
