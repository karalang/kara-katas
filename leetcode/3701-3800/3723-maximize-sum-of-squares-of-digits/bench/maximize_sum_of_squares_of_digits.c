/* Bench for LeetCode #3723: the star
 * arm on 300 cases generated in the
 * loop, each num in 2000..8000 then sum
 * in 1..30000, from the LCG seeded 3723
 * (state = (state * 1103515245 + 12345)
 * % 2147483648, draw = state / 65536),
 * continuing across cases. Each case
 * builds the count-form answer (9s, at
 * most one partial digit, zeros, or ""
 * when sum > 9 * num); generation is
 * inside the timed region for every
 * implementation. The sink folds each
 * answer string with fold_str
 * (fold(check, len), then fold(acc,
 * code) per character, fold(c, v) =
 * (c * 131 + v) % 1000000007) and prints
 * "300 cases: checksum N". */

#include <stdio.h>
#include <string.h>

#define MAX_NUM 8000

static char buf[MAX_NUM + 1];

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245LL + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3723;
    long long check = 0;
    for (int c = 0; c < 300; c++) {
        long long num =
            2000 + next_random(&seed) % 6001;
        long long sum =
            1 + next_random(&seed) % 30000;
        long long len = 0;
        if (sum >= 0 && sum <= 9 * num) {
            long long nines = sum / 9;
            long long rem = sum % 9;
            long long zeros = num - nines;
            memset(buf, '9', (size_t)nines);
            len = nines;
            if (rem > 0) {
                buf[len++] = (char)('0' + rem);
                zeros -= 1;
            }
            memset(buf + len, '0',
                (size_t)zeros);
            len += zeros;
        }
        buf[len] = '\0';
        check = (check * 131 + len)
            % 1000000007LL;
        for (long long i = 0; i < len; i++)
            check = (check * 131
                + (unsigned char)buf[i])
                % 1000000007LL;
    }
    printf("300 cases: checksum %lld\n", check);
    return 0;
}
