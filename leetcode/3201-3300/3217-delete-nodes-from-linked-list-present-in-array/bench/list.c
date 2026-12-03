// Mirror of list.kara (the ★ arm) and its bench: nodes allocated one by
// one with malloc, the values to delete in an open-addressed hash set of
// 65536 slots, and a dummy node in front of the head.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

struct ListNode {
    int64_t val;
    struct ListNode *next;
};

#define SLOTS 65536

static int64_t seed = 3217;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static uint64_t slot_of(int64_t v) { return ((uint64_t)v * 0x9E3779B97F4A7C15ULL) >> 48; }

static struct ListNode *build(const int64_t *values, int64_t n) {
    struct ListNode *head = NULL;
    for (int64_t i = n - 1; i >= 0; i--) {
        struct ListNode *node = malloc(sizeof *node);
        node->val = values[i];
        node->next = head;
        head = node;
    }
    return head;
}

// reads the values back and frees the list, as the Kara arm's list is
// dropped once read
static int64_t *values_of(struct ListNode *head, int64_t *len) {
    int64_t cap = 16, n = 0;
    int64_t *out = malloc(cap * sizeof *out);
    while (head != NULL) {
        if (n == cap) {
            cap *= 2;
            out = realloc(out, cap * sizeof *out);
        }
        out[n++] = head->val;
        struct ListNode *next = head->next;
        free(head);
        head = next;
    }
    *len = n;
    return out;
}

static struct ListNode *modified_list(const int64_t *nums, int64_t m, struct ListNode *head) {
    int64_t *keys = malloc(SLOTS * sizeof *keys);
    memset(keys, 0, SLOTS * sizeof *keys);
    for (int64_t i = 0; i < m; i++) {
        uint64_t h = slot_of(nums[i]);
        while (keys[h] != 0 && keys[h] != nums[i]) h = (h + 1) & (SLOTS - 1);
        keys[h] = nums[i];
    }
    struct ListNode dummy = {0, head};
    struct ListNode *prev = &dummy;
    while (prev->next != NULL) {
        struct ListNode *node = prev->next;
        uint64_t h = slot_of(node->val);
        while (keys[h] != 0 && keys[h] != node->val) h = (h + 1) & (SLOTS - 1);
        if (keys[h] == node->val) {
            prev->next = node->next;
            free(node);
        } else {
            prev = node;
        }
    }
    free(keys);
    return dummy.next;
}

int main(void) {
    int64_t *values = malloc(100000 * sizeof *values);
    int64_t *nums = malloc(20000 * sizeof *nums);
    for (int i = 0; i < 100000; i++) values[i] = 1 + next_random() % 30000;
    for (int i = 0; i < 20000; i++) nums[i] = 1 + next_random() % 30000;
    int64_t total = 0, check = 0;
    for (int r = 0; r < 120; r++) {
        int64_t len;
        int64_t *left = values_of(modified_list(nums, 20000, build(values, 100000)), &len);
        total += len;
        check = (check * 31 + left[r % len]) % 1000000007;
        free(left);
    }
    printf("100000 nodes, 20000 values to delete, 120 rounds: kept sum %lld, checksum %lld\n", (long long)total, (long long)check);
    free(values);
    free(nums);
    return 0;
}
