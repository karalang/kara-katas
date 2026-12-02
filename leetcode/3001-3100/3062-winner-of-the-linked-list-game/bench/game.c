// LeetCode #3062 -- the bench twin of game.kara in C, the nodes
// allocated one by one with malloc.
#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

struct ListNode {
    int64_t val;
    struct ListNode *next;
};

static const char *game_result(const struct ListNode *head) {
    int even = 0, odd = 0;
    for (const struct ListNode *cur = head; cur; cur = cur->next->next) {
        if (cur->val > cur->next->val) even++;
        else odd++;
    }
    return even > odd ? "Even" : odd > even ? "Odd" : "Tie";
}

static int64_t seed = 3062;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648;
    return seed / 65536;
}

int main(void) {
    enum { COUNT = 10000, PAIRS = 50, ROUNDS = 150 };
    struct ListNode **lists = malloc(sizeof(struct ListNode *) * COUNT);
    int64_t values[2 * PAIRS];
    for (int c = 0; c < COUNT; c++) {
        for (int p = 0; p < PAIRS; p++) {
            values[2 * p] = 2 + 2 * (next_random() % 50);
            values[2 * p + 1] = 1 + 2 * (next_random() % 50);
        }
        struct ListNode *head = NULL;
        for (int i = 2 * PAIRS - 1; i >= 0; i--) {
            struct ListNode *node = malloc(sizeof *node);
            node->val = values[i];
            node->next = head;
            head = node;
        }
        lists[c] = head;
    }
    int64_t check = 0;
    for (int round = 0; round < ROUNDS; round++)
        for (int c = 0; c < COUNT; c++) {
            const char *result = game_result(lists[c]);
            int64_t k = strcmp(result, "Even") == 0 ? 1 : strcmp(result, "Odd") == 0 ? 2 : 3;
            check = (check * 31 + k + round) % 1000000007;
        }
    printf("%d lists of %d nodes, %d rounds: checksum %lld\n", COUNT, 2 * PAIRS, ROUNDS, (long long)check);
    for (int c = 0; c < COUNT; c++)
        while (lists[c]) {
            struct ListNode *next = lists[c]->next;
            free(lists[c]);
            lists[c] = next;
        }
    free(lists);
    return 0;
}
