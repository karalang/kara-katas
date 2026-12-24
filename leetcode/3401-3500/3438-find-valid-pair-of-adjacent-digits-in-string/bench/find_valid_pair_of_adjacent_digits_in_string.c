// LeetCode #3438 bench -- C: the star arm (frequency
// table plus adjacent-pair scan) on 200000 random strings
// from the LCG: 2..20 digits over '1'..='m' with m in
// 1..5, the harness generation scaled up, so valid pairs
// occur often and the scan often stops early. The
// checksum folds in each answer as its two-digit value,
// or 0 for the empty answer. The answer is returned as
// that two-digit value directly, 0 for none.
#include <stdio.h>

static long long find_valid_pair(const char *s, long long n) {
    long long freq[10] = {0};
    for (long long i = 0; i < n; i++) {
        freq[s[i] - '0']++;
    }
    for (long long i = 0; i + 1 < n; i++) {
        long long a = s[i] - '0';
        long long b = s[i + 1] - '0';
        if (a != b && freq[a] == a && freq[b] == b) {
            return a * 10 + b;
        }
    }
    return 0;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3438;
    long long check = 0;
    char s[20];
    for (int c = 0; c < 200000; c++) {
        long long n = 2 + next_random(&seed) % 19;
        long long m = 1 + next_random(&seed) % 5;
        for (long long i = 0; i < n; i++) {
            s[i] = (char)('1' + next_random(&seed) % m);
        }
        check = (check * 131 + find_valid_pair(s, n)) % 1000000007;
    }
    printf("200000 random cases: checksum %lld\n", check);
    return 0;
}
