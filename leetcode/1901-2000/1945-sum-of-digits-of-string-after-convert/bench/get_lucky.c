#include <stdio.h>
#include <stdint.h>

static int64_t get_lucky(const char *s, int64_t n, int64_t k) {
    int64_t sum = 0;
    for (int64_t i = 0; i < n; i++) {
        int64_t p = s[i] - 'a' + 1;
        sum += p / 10 + p % 10;
    }
    for (int64_t t = 1; t < k; t++) {
        int64_t next = 0;
        while (sum > 0) {
            next += sum % 10;
            sum /= 10;
        }
        sum = next;
    }
    return sum;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    int64_t seed = 1945;
    char words[10][100];
    for (int w = 0; w < 10; w++)
        for (int i = 0; i < 100; i++) words[w][i] = (char)('a' + next_random(&seed) % 26);
    int64_t check = 0;
    for (int i = 0; i < 1000000; i++)
        check = (check * 31 + get_lucky(words[check % 10], 100, 1 + check % 10) + 1) % 1000000007;
    printf("1000000 calls: checksum %lld\n", (long long)check);
    return 0;
}
