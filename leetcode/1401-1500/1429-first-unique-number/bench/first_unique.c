// LeetCode #1429 bench -- C: the star arm (counts array over the
// bounded value range + lazy queue) on 100000 init values and 100000
// adds from 0..10000, showing every 10 adds, LCG-drawn.
#include <stdio.h>

static int counts[10000];
static int queue[200000];

int main(void) {
    long long seed = 1429;
    int head = 0;
    int tail = 0;
    for (int i = 0; i < 100000; i++) {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        int value = (int)((seed / 65536) % 10000);
        if (++counts[value] == 1) queue[tail++] = value;
    }
    long long check = 0;
    for (int i = 0; i < 100000; i++) {
        seed = (seed * 1103515245 + 12345) % 2147483648;
        int value = (int)((seed / 65536) % 10000);
        if (++counts[value] == 1) queue[tail++] = value;
        if ((i + 1) % 10 == 0) {
            while (head < tail && counts[queue[head]] != 1) head++;
            int answer = head < tail ? queue[head] : -1;
            check = (check * 131 + answer + 1) % 1000000007;
        }
    }
    printf("100000 init, 100000 adds, show every 10: checksum %lld\n", check);
    return 0;
}
