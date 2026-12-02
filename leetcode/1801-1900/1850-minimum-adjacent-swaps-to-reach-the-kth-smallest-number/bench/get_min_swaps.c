// LeetCode #1850: Minimum Adjacent Swaps to Reach the Kth Smallest Number
// -- the bench in C: the ★ arm over 5 * 10^4 calls on ten strings of 1000
// random digits, built once, each call's string and k, from 1 to 1000,
// drawn from the checksum so far. Each call is handed a pointer to the
// string, not a copy.
#include <stdint.h>
#include <stdio.h>
#include <string.h>

static void next_permutation(char *d, int64_t n) {
    int64_t i = n - 2;
    while (d[i] >= d[i + 1]) i -= 1;
    int64_t j = n - 1;
    while (d[j] <= d[i]) j -= 1;
    char t = d[i];
    d[i] = d[j];
    d[j] = t;
    for (int64_t a = i + 1, b = n - 1; a < b; a++, b--) {
        t = d[a];
        d[a] = d[b];
        d[b] = t;
    }
}

static int64_t get_min_swaps(const char *num, int64_t k) {
    int64_t n = (int64_t)strlen(num);
    char target[1001], current[1001];
    memcpy(target, num, (size_t)n);
    memcpy(current, num, (size_t)n);
    for (int64_t s = 0; s < k; s++) next_permutation(target, n);
    int64_t swaps = 0;
    for (int64_t i = 0; i < n; i++) {
        int64_t j = i;
        while (current[j] != target[i]) j += 1;
        while (j > i) {
            char t = current[j];
            current[j] = current[j - 1];
            current[j - 1] = t;
            j -= 1;
            swaps += 1;
        }
    }
    return swaps;
}

static int64_t seed = 1850;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static char nums[10][1001];

int main(void) {
    for (int s = 0; s < 10; s++) {
        for (int i = 0; i < 1000; i++) nums[s][i] = (char)('0' + next_random() % 10);
        nums[s][1000] = 0;
    }
    int64_t check = 0;
    for (int64_t call = 0; call < 50000; call++) {
        int64_t k = 1 + (check + call) % 1000;
        check = (check * 31 + get_min_swaps(nums[(check * 7 + call) % 10], k)) % 1000000007;
    }
    printf("50000 calls: checksum %lld\n", (long long)check);
    return 0;
}
