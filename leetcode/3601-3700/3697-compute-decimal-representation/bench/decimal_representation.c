// Bench for LeetCode #3697: the star arm on
// 500000 cases generated in the loop. The
// LCG seeded 3697 -- state = (state *
// 1103515245 + 12345) % 2147483648, draw =
// state / 65536 -- continues across cases,
// and each case combines two draws as n = 1
// + (d1 * 32768 + d2) % 1000000000, so n
// ranges over the constraint span toward the
// 10^9 ceiling and most cases are nine-digit
// numbers with a mix of zero and non-zero
// digits. Each case peels digits from the
// right, pushes digit * place for each
// non-zero digit, and reverses into
// descending order; generation is inside the
// timed region for every implementation. The
// sink folds the answer length and then each
// component in order with fold(check, v) =
// (check * 131 + v) % 1000000007, and prints
// "500000 cases: checksum N".

#include <stdint.h>
#include <stdio.h>

static int64_t next_random(int64_t *state) {
    *state = (*state * 1103515245 + 12345)
        % 2147483648;
    return *state / 65536;
}

int main(void) {
    int64_t state = 3697;
    int64_t check = 0;
    for (int c = 0; c < 500000; c++) {
        int64_t n = 1
            + (next_random(&state) * 32768
                + next_random(&state))
                % 1000000000;
        int64_t ans[10];
        int len = 0;
        int64_t m = n;
        int64_t place = 1;
        while (m > 0) {
            int64_t digit = m % 10;
            if (digit != 0) {
                ans[len++] = digit * place;
            }
            m /= 10;
            place *= 10;
        }
        for (int i = 0, j = len - 1; i < j;
                i++, j--) {
            int64_t tmp = ans[i];
            ans[i] = ans[j];
            ans[j] = tmp;
        }
        check = (check * 131 + len)
            % 1000000007;
        for (int i = 0; i < len; i++) {
            check = (check * 131 + ans[i])
                % 1000000007;
        }
    }
    printf("500000 cases: checksum %lld\n",
        (long long)check);
    return 0;
}
