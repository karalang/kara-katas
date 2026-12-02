// LeetCode #1958 bench: 100 random boards built once, each cell free one
// time in 3, then 3 * 10^6 calls of the ★ arm, each on the board, the cell
// and the color the checksum so far picks.

package main

import "fmt"

// from the move, each of the eight directions walked over the other
// color's pieces
func checkMove(board [][]byte, rMove, cMove int64, color byte) bool {
	other := byte('B')
	if color == 'B' {
		other = 'W'
	}
	for dr := int64(-1); dr < 2; dr++ {
		for dc := int64(-1); dc < 2; dc++ {
			if dr == 0 && dc == 0 {
				continue
			}
			r, c := rMove+dr, cMove+dc
			passed := 0
			for r >= 0 && r < 8 && c >= 0 && c < 8 && board[r][c] == other {
				r += dr
				c += dc
				passed++
			}
			if passed > 0 && r >= 0 && r < 8 && c >= 0 && c < 8 && board[r][c] == color {
				return true
			}
		}
	}
	return false
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	seed := int64(1958)
	boards := make([][][]byte, 0, 100)
	for b := 0; b < 100; b++ {
		board := make([][]byte, 0, 8)
		for r := 0; r < 8; r++ {
			row := make([]byte, 0, 8)
			for c := 0; c < 8; c++ {
				x := nextRandom(&seed) % 3
				if x == 0 {
					row = append(row, '.')
				} else if x == 1 {
					row = append(row, 'B')
				} else {
					row = append(row, 'W')
				}
			}
			board = append(board, row)
		}
		boards = append(boards, board)
	}
	check := int64(0)
	for k := 0; k < 3000000; k++ {
		cell := check % 64
		color := byte('W')
		if check%2 == 0 {
			color = 'B'
		}
		add := int64(3)
		if checkMove(boards[check%100], cell/8, cell%8, color) {
			add = 7
		}
		check = (check*31 + add) % 1000000007
	}
	fmt.Printf("3000000 calls: checksum %d\n", check)
}
