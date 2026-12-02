// LeetCode #1926: Nearest Exit from Entrance in Maze -- bench: the ★ arm
// over 20 mazes of 100 by 100 built once, 4000 calls
package main

import "fmt"

type item struct{ r, c, d int64 }

func nearestExit(maze [][]byte, entrance []int64) int64 {
	rows, cols := int64(len(maze)), int64(len(maze[0]))
	seen := make([][]bool, rows)
	for i := range seen {
		seen[i] = make([]bool, cols)
	}
	queue := []item{}
	seen[entrance[0]][entrance[1]] = true
	queue = append(queue, item{entrance[0], entrance[1], 0})
	steps := [4][2]int64{{0, 1}, {1, 0}, {0, -1}, {-1, 0}}
	for len(queue) > 0 {
		it := queue[0]
		queue = queue[1:]
		for _, s := range steps {
			nr, nc := it.r+s[0], it.c+s[1]
			if nr < 0 || nc < 0 || nr >= rows || nc >= cols {
				continue
			}
			if maze[nr][nc] == '+' || seen[nr][nc] {
				continue
			}
			if nr == 0 || nc == 0 || nr == rows-1 || nc == cols-1 {
				return it.d + 1
			}
			seen[nr][nc] = true
			queue = append(queue, item{nr, nc, it.d + 1})
		}
	}
	return -1
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func mazeOf(seed *int64) [][]byte {
	maze := make([][]byte, 100)
	for r := 0; r < 100; r++ {
		row := make([]byte, 100)
		for c := 0; c < 100; c++ {
			border := r == 0 || c == 0 || r == 99 || c == 99
			if border || nextRandom(seed)%10 < 3 {
				row[c] = '+'
			} else {
				row[c] = '.'
			}
		}
		maze[r] = row
	}
	gap := 1 + nextRandom(seed)%98
	maze[99][gap] = '.'
	maze[98][gap] = '.'
	return maze
}

func main() {
	seed := int64(1926)
	mazes := [][][]byte{}
	for t := 0; t < 20; t++ {
		mazes = append(mazes, mazeOf(&seed))
	}
	check := int64(0)
	for i := int64(0); i < 4000; i++ {
		maze := mazes[(check+i)%20]
		r := 1 + (check+7*i)%98
		c := 1 + (check/98+13*i)%98
		got := int64(0)
		if maze[r][c] == '.' {
			got = nearestExit(maze, []int64{r, c})
		}
		check = (check*31 + got + 1) % 1000000007
	}
	fmt.Printf("4000 calls: checksum %d\n", check)
}
