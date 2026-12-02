// LeetCode #3078 bench -- the ★ arm: every top-left corner in row-major
// order, each window checked cell by cell with two tables, letter to
// digit and digit to letter.
package main

import "fmt"

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func findPattern(board [][]int64, pattern []string) [2]int64 {
	h, w := len(pattern), len(pattern[0])
	for r := 0; r+h <= len(board); r++ {
		for c := 0; c+w <= len(board[0]); c++ {
			var digitOf [26]int64
			var letterOf [10]int64
			for x := range digitOf {
				digitOf[x] = -1
			}
			for x := range letterOf {
				letterOf[x] = -1
			}
			fits := true
			for i := 0; i < h; i++ {
				for j := 0; j < w; j++ {
					d := board[r+i][c+j]
					p := pattern[i][j]
					if p >= '0' && p <= '9' {
						fits = fits && int64(p-'0') == d
					} else {
						l := int64(p - 'a')
						if digitOf[l] == -1 && letterOf[d] == -1 {
							digitOf[l] = d
							letterOf[d] = l
						}
						fits = fits && digitOf[l] == d && letterOf[d] == l
					}
				}
			}
			if fits {
				return [2]int64{int64(r), int64(c)}
			}
		}
	}
	return [2]int64{-1, -1}
}

func main() {
	count, size, rounds := 100, 50, 10
	letters := "abcdefghij"
	seed := int64(3078)
	boards := make([][][]int64, count)
	patterns := make([][]string, count)
	for k := 0; k < count; k++ {
		boards[k] = make([][]int64, size)
		for i := range boards[k] {
			boards[k][i] = make([]int64, size)
			for j := range boards[k][i] {
				boards[k][i][j] = nextRandom(&seed) % 10
			}
		}
		for i := 0; i < 4; i++ {
			row := make([]byte, 4)
			for j := 0; j < 4; j++ {
				row[j] = letters[boards[k][size-4+i][size-4+j]]
			}
			patterns[k] = append(patterns[k], string(row))
		}
	}
	var check int64
	for round := 0; round < rounds; round++ {
		for k := 0; k < count; k++ {
			at := findPattern(boards[k], patterns[k])
			check = (check*31 + at[0]*64 + at[1] + int64(round)) % 1000000007
		}
	}
	fmt.Printf("%d boards of %d x %d, %d rounds: checksum %d\n", count, size, size, rounds, check)
}
