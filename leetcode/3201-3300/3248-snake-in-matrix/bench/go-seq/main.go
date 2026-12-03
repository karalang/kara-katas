// LeetCode #3248 -- the snake's row and column, moved one cell for each
// command; the answer is the cell's number, row * n + column. O(k)
package main

import "fmt"

var seed int64 = 3248

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func finalPositionOfSnake(n int64, commands []string) int64 {
	row, col := int64(0), int64(0)
	for _, command := range commands {
		switch command {
		case "UP":
			row--
		case "DOWN":
			row++
		case "LEFT":
			col--
		default:
			col++
		}
	}
	return row*n + col
}

func randomWalk(n int64, count int) []string {
	// count commands from cell 0, each drawn from the four until one
	// keeps the snake in the grid
	names := [4]string{"UP", "RIGHT", "DOWN", "LEFT"}
	steps := [4][2]int64{{-1, 0}, {0, 1}, {1, 0}, {0, -1}}
	row, col := int64(0), int64(0)
	commands := make([]string, 0, count)
	for len(commands) < count {
		d := nextRandom() % 4
		r, c := row+steps[d][0], col+steps[d][1]
		if 0 <= r && r < n && 0 <= c && c < n {
			row, col = r, c
			commands = append(commands, names[d])
		}
	}
	return commands
}

func main() {
	// 20000 random walks of 100 commands on a 10 by 10 grid, the
	// constraints' most, all drawn before any is answered; each answered
	// 30 times
	walks := make([][]string, 20000)
	for w := range walks {
		walks[w] = randomWalk(10, 100)
	}
	total, check := int64(0), int64(0)
	for round := 0; round < 30; round++ {
		for _, walk := range walks {
			cell := finalPositionOfSnake(10, walk)
			total += cell
			check = (check*31 + cell) % 1000000007
		}
	}
	fmt.Printf("20000 walks of 100 commands, 30 rounds: cell sum %d, checksum %d\n", total, check)
}
