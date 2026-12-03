// LeetCode #3248 -- the snake's row and column, moved one cell for each
// command; the answer is the cell's number, row * n + column. O(k)

#include <stdint.h>
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#define WALKS 20000
#define COMMANDS 100

static int64_t seed = 3248;

static int64_t next_random(void) {
    seed = (seed * 1103515245 + 12345) % 2147483648LL;
    return seed / 65536;
}

static int64_t final_position_of_snake(int64_t n, char *const *commands, int64_t count) {
    int64_t row = 0, col = 0;
    for (int64_t k = 0; k < count; k++) {
        const char *command = commands[k];
        if (strcmp(command, "UP") == 0) row -= 1;
        else if (strcmp(command, "DOWN") == 0) row += 1;
        else if (strcmp(command, "LEFT") == 0) col -= 1;
        else col += 1;
    }
    return row * n + col;
}

static char **random_walk(int64_t n, int64_t count) {
    // count commands from cell 0, each drawn from the four until one
    // keeps the snake in the grid; each command its own string
    static const char *names[4] = {"UP", "RIGHT", "DOWN", "LEFT"};
    static const int64_t steps[4][2] = {{-1, 0}, {0, 1}, {1, 0}, {0, -1}};
    char **commands = malloc(sizeof(char *) * count);
    int64_t row = 0, col = 0, len = 0;
    while (len < count) {
        int64_t d = next_random() % 4;
        int64_t r = row + steps[d][0], c = col + steps[d][1];
        if (0 <= r && r < n && 0 <= c && c < n) {
            row = r;
            col = c;
            commands[len++] = strdup(names[d]);
        }
    }
    return commands;
}

int main(void) {
    // 20000 random walks of 100 commands on a 10 by 10 grid, the
    // constraints' most, all drawn before any is answered; each answered
    // 30 times
    char **walks[WALKS];
    for (int w = 0; w < WALKS; w++) walks[w] = random_walk(10, COMMANDS);
    int64_t total = 0, check = 0;
    for (int round = 0; round < 30; round++) {
        for (int w = 0; w < WALKS; w++) {
            int64_t cell = final_position_of_snake(10, walks[w], COMMANDS);
            total += cell;
            check = (check * 31 + cell) % 1000000007;
        }
    }
    for (int w = 0; w < WALKS; w++) {
        for (int k = 0; k < COMMANDS; k++) free(walks[w][k]);
        free(walks[w]);
    }
    printf("20000 walks of 100 commands, 30 rounds: cell sum %lld, checksum %lld\n", (long long)total,
           (long long)check);
    return 0;
}
