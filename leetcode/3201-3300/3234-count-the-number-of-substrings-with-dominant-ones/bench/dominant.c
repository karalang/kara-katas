// LeetCode #3234 -- a substring with z zeros needs at least z * z ones,
// so z * z + z <= n and no start has to look past about sqrt(n) zeros.
// From each start, the ends with exactly z zeros form one stretch
// between two zeros, and those long enough, z * z + z or more, all
// count. O(n sqrt(n))

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>

static int64_t number_of_substrings(const char *s, int64_t n) {
    int64_t *zeros = malloc(sizeof(int64_t) * (n + 1));
    int64_t m = 0;
    for (int64_t i = 0; i < n; i++) {
        if (s[i] == '0') {
            zeros[m++] = i;
        }
    }
    int64_t total = 0;
    int64_t k = 0;
    for (int64_t i = 0; i < n; i++) {
        /* zeros[k] is the first zero at or after i */
        while (k < m && zeros[k] < i) {
            k++;
        }
        for (int64_t z = 0; z * z + z <= n; z++) {
            /* ends with exactly z zeros run from lo to hi */
            int64_t lo = z == 0 ? i : zeros[k + z - 1];
            int64_t hi = k + z < m ? zeros[k + z] - 1 : n - 1;
            int64_t need = i + z * z + z - 1;
            int64_t from = lo > need ? lo : need;
            if (hi >= from) {
                total += hi - from + 1;
            }
            if (k + z >= m) {
                break;
            }
        }
    }
    free(zeros);
    return total;
}

static int64_t next_random(int64_t *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    /* 3 strings of 40000 digits, the constraints' most, a 0 one time in
       2 to 50; all drawn before any is answered */
    int64_t seed = 3234;
    char *strings[3];
    for (int t = 0; t < 3; t++) {
        int64_t zero_in = 2 + next_random(&seed) % 49;
        strings[t] = malloc(40000);
        for (int64_t i = 0; i < 40000; i++) {
            strings[t][i] = next_random(&seed) % zero_in == 0 ? '0' : '1';
        }
    }
    int64_t total = 0;
    int64_t check = 0;
    for (int t = 0; t < 3; t++) {
        int64_t count = number_of_substrings(strings[t], 40000);
        total += count;
        check = (check * 31 + count % 1000003) % 1000000007;
        free(strings[t]);
    }
    printf("3 strings of 40000 digits: substring sum %lld, checksum %lld\n", (long long)total, (long long)check);
    return 0;
}
