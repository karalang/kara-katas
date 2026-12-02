// LeetCode #3063 -- the bench twin of freq.kara in C: the counts in an
// open-addressed hash table of 256 slots (a list holds at most 100
// distinct values), then a new list built from them, its nodes
// allocated one by one with malloc.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

struct ListNode {
    int64_t val;
    struct ListNode *next;
};

#define SLOTS 256

static struct ListNode *frequencies_of_elements(const struct ListNode *head) {
    int64_t keys[SLOTS], counts[SLOTS];
    memset(counts, 0, sizeof counts);
    for (const struct ListNode *cur = head; cur != NULL; cur = cur->next) {
        uint64_t h = ((uint64_t)cur->val * 0x9E3779B97F4A7C15ULL) >> 56;
        while (counts[h] != 0 && keys[h] != cur->val) {
            h = (h + 1) & (SLOTS - 1);
        }
        keys[h] = cur->val;
        counts[h]++;
    }
    struct ListNode *result = NULL;
    for (int s = 0; s < SLOTS; s++) {
        if (counts[s] != 0) {
            struct ListNode *node = malloc(sizeof *node);
            node->val = counts[s];
            node->next = result;
            result = node;
        }
    }
    return result;
}

static int64_t seed = 3063;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

int main(void) {
    const int64_t count = 10000, nodes = 100, rounds = 20;
    const int64_t tops[3] = {10, 100, 100000};
    struct ListNode **lists = malloc(sizeof(struct ListNode *) * count);
    int64_t values[100];
    for (int64_t c = 0; c < count; c++) {
        int64_t top = tops[next_random() % 3];
        for (int64_t i = 0; i < nodes; i++) {
            values[i] = 1 + next_random() % top;
        }
        struct ListNode *head = NULL;
        for (int64_t i = nodes - 1; i >= 0; i--) {
            struct ListNode *node = malloc(sizeof *node);
            node->val = values[i];
            node->next = head;
            head = node;
        }
        lists[c] = head;
    }
    int64_t check = 0;
    for (int64_t round = 0; round < rounds; round++) {
        for (int64_t c = 0; c < count; c++) {
            int64_t sum = 0;
            struct ListNode *cur = frequencies_of_elements(lists[c]);
            while (cur != NULL) {
                struct ListNode *next = cur->next;
                sum += cur->val * cur->val + 1000;
                free(cur);
                cur = next;
            }
            check = (check * 31 + sum + round) % 1000000007;
        }
    }
    printf("%lld lists of %lld nodes, %lld rounds: checksum %lld\n", (long long)count, (long long)nodes, (long long)rounds, (long long)check);
    for (int64_t c = 0; c < count; c++) {
        struct ListNode *cur = lists[c];
        while (cur != NULL) {
            struct ListNode *next = cur->next;
            free(cur);
            cur = next;
        }
    }
    free(lists);
    return 0;
}
