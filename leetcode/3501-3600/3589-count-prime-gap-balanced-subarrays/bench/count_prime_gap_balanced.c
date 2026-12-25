// Bench for LeetCode #3589: the star arm (sieve to the
// largest value, prime positions and values,
// a sliding window over the prime subsequence
// held by two monotonic deques, and gap-prefix
// contributions per last prime) on 20 cases of
// n = 50000 (the constraint ceiling) with
// k = 2000, generated in the loop from the LCG
// (seed 3589, continuing across cases): each
// value combines two draws as (hi * 32768 +
// lo) % 50000 + 1, so about a tenth of the
// values are prime and the k = 2000 window over
// their values keeps advancing. Generation is
// inside the timed region for every
// implementation, and so is the sieve inside
// count_prime_gap_balanced, which runs once
// per case. The sink folds every answer as
// check = (check * 131 + got) % 1000000007
// and prints "20 cases: checksum N".
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

static long long count_prime_gap_balanced(
        const long long *nums, long long n,
        long long k) {
    if (n < 2 || k < 0) {
        return 0;
    }
    long long maxv = 2;
    for (long long i = 0; i < n; i++) {
        if (nums[i] > maxv) {
            maxv = nums[i];
        }
    }
    char *is_prime = malloc(
        (size_t)(maxv + 1));
    memset(is_prime, 1, (size_t)(maxv + 1));
    is_prime[0] = 0;
    if (maxv >= 1) {
        is_prime[1] = 0;
    }
    for (long long i = 2; i * i <= maxv; i++) {
        if (is_prime[i]) {
            for (long long j = i * i;
                    j <= maxv; j += i) {
                is_prime[j] = 0;
            }
        }
    }
    long long *pos = malloc(
        (size_t)n * sizeof(long long));
    long long *val = malloc(
        (size_t)n * sizeof(long long));
    long long m = 0;
    for (long long i = 0; i < n; i++) {
        if (nums[i] >= 2 && is_prime[nums[i]]) {
            pos[m] = i;
            val[m] = nums[i];
            m++;
        }
    }
    free(is_prime);
    if (m < 2) {
        free(pos);
        free(val);
        return 0;
    }
    long long *pref = malloc(
        (size_t)(m + 1) * sizeof(long long));
    pref[0] = 0;
    for (long long i = 0; i < m; i++) {
        long long prev = i == 0 ? -1 : pos[i - 1];
        pref[i + 1] = pref[i] + pos[i] - prev;
    }
    long long *min_dq = malloc(
        (size_t)m * sizeof(long long));
    long long *max_dq = malloc(
        (size_t)m * sizeof(long long));
    long long min_len = 0, max_len = 0;
    long long min_head = 0, max_head = 0;
    long long left = 0, ans = 0;
    for (long long r = 0; r < m; r++) {
        while (min_len > min_head
                && val[min_dq[min_len - 1]]
                    >= val[r]) {
            min_len--;
        }
        min_dq[min_len++] = r;
        while (max_len > max_head
                && val[max_dq[max_len - 1]]
                    <= val[r]) {
            max_len--;
        }
        max_dq[max_len++] = r;
        while (val[max_dq[max_head]]
                - val[min_dq[min_head]] > k) {
            if (min_dq[min_head] == left) {
                min_head++;
            }
            if (max_dq[max_head] == left) {
                max_head++;
            }
            left++;
        }
        if (r >= 1 && left <= r - 1) {
            long long right_gap =
                (r + 1 < m ? pos[r + 1] : n)
                - pos[r];
            ans += right_gap
                * (pref[r] - pref[left]);
        }
    }
    free(pos);
    free(val);
    free(pref);
    free(min_dq);
    free(max_dq);
    return ans;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245LL + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

int main(void) {
    long long seed = 3589;
    long long check = 0;
    long long *nums = malloc(
        50000 * sizeof(long long));
    for (int c = 0; c < 20; c++) {
        for (int i = 0; i < 50000; i++) {
            long long hi = next_random(&seed);
            long long lo = next_random(&seed);
            nums[i] = (hi * 32768 + lo)
                % 50000 + 1;
        }
        long long got =
            count_prime_gap_balanced(
                nums, 50000, 2000);
        check = (check * 131 + got)
            % 1000000007LL;
    }
    free(nums);
    printf("20 cases: checksum %lld\n", check);
    return 0;
}
