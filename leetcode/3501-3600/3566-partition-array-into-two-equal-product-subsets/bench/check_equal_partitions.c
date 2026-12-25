// LeetCode #3566 bench -- C: the star
// arm (recursive depth-first assignment
// in array order, side A before side B,
// pruning an assignment whose side
// product would exceed target, both
// sides nonempty at the leaf) on 20000
// cases of n = 12 generated in the loop
// from the LCG (seed 3566): a mode
// uniform in 0..2 -- constructive
// equal-product groups (triples [x * y,
// x, y] and quadruples [a, b * c, b, a
// * c] with distinct elements,
// shuffled), the same construction at
// target + 1, or distinct values
// uniform in 1..100 with a target
// uniform in 1..100000. Generation is
// inside the timed region for every
// implementation. The sink folds each
// boolean result as check = (check *
// 131 + (got as i64) + 1) % 1000000007.

#include <stdio.h>

static int assign(const long long *nums,
        long long n, long long target,
        long long i, long long prod_a,
        long long prod_b, long long count_a,
        long long count_b) {
    if (i == n) {
        return prod_a == target
            && prod_b == target
            && count_a > 0 && count_b > 0;
    }
    long long x = nums[i];
    if (prod_a <= target / x
            && assign(nums, n, target, i + 1,
                prod_a * x, prod_b,
                count_a + 1, count_b)) {
        return 1;
    }
    if (prod_b <= target / x
            && assign(nums, n, target, i + 1,
                prod_a, prod_b * x,
                count_a, count_b + 1)) {
        return 1;
    }
    return 0;
}

static int check_equal_partitions(
        const long long *nums, long long n,
        long long target) {
    if (n < 2 || target < 1) return 0;
    return assign(nums, n, target, 0, 1, 1,
        0, 0);
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345)
        % 2147483648LL;
    return *seed / 65536;
}

static int distinct_from(const long long *nums,
        long long n, const long long *elems,
        long long m) {
    for (long long i = 0; i < m; i++) {
        if (elems[i] > 100) return 0;
        for (long long j = 0; j < m; j++) {
            if (i < j && elems[i] == elems[j])
                return 0;
        }
        for (long long j = 0; j < n; j++) {
            if (nums[j] == elems[i]) return 0;
        }
    }
    return 1;
}

static void constructed_case(long long *seed,
        long long n, long long *nums,
        long long *target_out) {
    long long len = 0;
    long long target = 1;
    long long rem = n;
    while (rem > 0) {
        if (rem == 5) {
            nums[len++] = 1;
            rem -= 1;
            continue;
        }
        long long size;
        if (rem == 3 || rem == 6) {
            size = 3;
        } else if (rem == 4) {
            size = 4;
        } else if (next_random(seed) % 2 == 0) {
            size = 3;
        } else {
            size = 4;
        }
        long long elems[4];
        long long factor = 1;
        int ok = 0;
        while (!ok) {
            if (size == 3) {
                long long x =
                    2 + next_random(seed) % 11;
                long long y =
                    2 + next_random(seed) % 11;
                elems[0] = x * y;
                elems[1] = x;
                elems[2] = y;
                factor = x * y;
            } else {
                long long a =
                    2 + next_random(seed) % 11;
                long long b =
                    2 + next_random(seed) % 11;
                long long c =
                    2 + next_random(seed) % 5;
                elems[0] = a;
                elems[1] = b * c;
                elems[2] = b;
                elems[3] = a * c;
                factor = a * b * c;
            }
            ok = distinct_from(nums, len,
                elems, size);
        }
        for (long long i = 0; i < size; i++)
            nums[len++] = elems[i];
        target *= factor;
        rem -= size;
    }
    for (long long i = len - 1; i > 0; i--) {
        long long j =
            next_random(seed) % (i + 1);
        long long tmp = nums[i];
        nums[i] = nums[j];
        nums[j] = tmp;
    }
    *target_out = target;
}

static void make_case(long long *seed,
        long long n, long long *nums,
        long long *target_out) {
    long long mode = next_random(seed) % 3;
    if (mode == 2) {
        long long len = 0;
        while (len < n) {
            long long v =
                1 + next_random(seed) % 100;
            int seen = 0;
            for (long long i = 0; i < len; i++) {
                if (nums[i] == v) seen = 1;
            }
            if (!seen) nums[len++] = v;
        }
        *target_out =
            1 + next_random(seed) % 100000;
        return;
    }
    constructed_case(seed, n, nums,
        target_out);
    if (mode == 1) *target_out += 1;
}

int main(void) {
    long long seed = 3566;
    long long check = 0;
    for (long long c = 0; c < 20000; c++) {
        long long nums[12];
        long long target;
        make_case(&seed, 12, nums, &target);
        long long got =
            check_equal_partitions(nums, 12,
                target);
        check = (check * 131 + got + 1)
            % 1000000007LL;
    }
    printf("20000 cases: checksum %lld\n",
        check);
    return 0;
}
