/* LeetCode #2459 bench -- C: the star arm (cycle
   decomposition against both sorted targets) on 2000
   random cases from the LCG: permutations of 0..n-1 with
   n in 1..1000, Fisher-Yates from the back. The array and
   the visited flags live in fixed stack buffers where the
   others allocate a vector per case. */
#include <stdio.h>
#include <string.h>

static long long target_cost(const long long *nums, long long n,
                             long long shift, long long blank_target) {
    unsigned char visited[1000];
    memset(visited, 0, sizeof(visited));
    long long total = 0;
    for (long long i = 0; i < n; i++) {
        if (visited[i] || (nums[i] + shift) % n == i) {
            visited[i] = 1;
            continue;
        }
        long long length = 0;
        int contains_blank = 0;
        long long j = i;
        while (!visited[j]) {
            visited[j] = 1;
            length += 1;
            if (j == blank_target) contains_blank = 1;
            j = (nums[j] + shift) % n;
        }
        total += contains_blank ? length - 1 : length + 1;
    }
    return total;
}

static long long sort_array(const long long *nums, long long n) {
    if (n <= 1) return 0;
    long long front = target_cost(nums, n, 0, 0);
    long long back = target_cost(nums, n, n - 1, n - 1);
    return front < back ? front : back;
}

static long long next_random(long long *seed) {
    *seed = (*seed * 1103515245 + 12345) % 2147483648;
    return *seed / 65536;
}

int main(void) {
    long long seed = 2459;
    long long check = 0;
    for (int c = 0; c < 2000; c++) {
        long long n = 1 + next_random(&seed) % 1000;
        long long nums[1000];
        for (long long i = 0; i < n; i++) nums[i] = i;
        for (long long i = n - 1; i > 0; i--) {
            long long j = next_random(&seed) % (i + 1);
            long long tmp = nums[i];
            nums[i] = nums[j];
            nums[j] = tmp;
        }
        long long got = sort_array(nums, n);
        check = (check * 131 + got) % 1000000007;
    }
    printf("2000 random cases: checksum %lld\n", check);
    return 0;
}
