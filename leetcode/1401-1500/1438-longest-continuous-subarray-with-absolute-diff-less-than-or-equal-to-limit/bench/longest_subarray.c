// LeetCode #1438 bench -- C: the ★ arm (two monotonic deques of
// indices, each a plain array walked by head and tail) on 200 windows
// of 100000 numbers at limit 500, each window's place in a pool of
// 200000 drawn numbers from 1 to 1000 taken from the checksum so far.

#include <stdint.h>
#include <stdio.h>

#define POOL 200000
#define WINDOW 100000

static int pool[POOL];
static int inc[WINDOW], dec[WINDOW];

static int longest_subarray(const int *nums, int n, int limit) {
    int inc_head = 0, inc_tail = 0; /* deque is inc[inc_head..inc_tail) */
    int dec_head = 0, dec_tail = 0;
    int left = 0, best = 0;
    for (int right = 0; right < n; right++) {
        while (inc_tail > inc_head && nums[inc[inc_tail - 1]] >= nums[right])
            inc_tail--;
        inc[inc_tail++] = right;
        while (dec_tail > dec_head && nums[dec[dec_tail - 1]] <= nums[right])
            dec_tail--;
        dec[dec_tail++] = right;
        while (nums[dec[dec_head]] - nums[inc[inc_head]] > limit) {
            if (dec[dec_head] == left) dec_head++;
            if (inc[inc_head] == left) inc_head++;
            left++;
        }
        if (right - left + 1 > best) best = right - left + 1;
    }
    return best;
}

int main(void) {
    int64_t seed = 1438;
    for (int i = 0; i < POOL; i++) {
        seed = (seed * 1103515245 + 12345) % 2147483648LL;
        pool[i] = (int)(seed % 1000 + 1);
    }
    int64_t check = 0;
    for (int r = 0; r < 200; r++) {
        int at = (int)((check + (int64_t)r * 7919) % 100001);
        check = (check * 131 + longest_subarray(pool + at, WINDOW, 500)) % 1000000007LL;
    }
    printf("200 windows of 100000 numbers: checksum %lld\n", (long long)check);
    return 0;
}
