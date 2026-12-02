// Mirror of moves.kara (the ★ arm) and its bench.
package main

import "fmt"

// the moves along one axis: the running surplus of rooks over lines
func spread(lines []int64, n int64) int64 {
	count := make([]int64, n)
	for _, line := range lines {
		count[line]++
	}
	var surplus, moves int64
	for line := int64(0); line < n; line++ {
		surplus += count[line] - 1
		if surplus < 0 {
			moves -= surplus
		} else {
			moves += surplus
		}
	}
	return moves
}

func minMoves(rooks [][2]int64) int64 {
	n := int64(len(rooks))
	rows := make([]int64, 0, n)
	columns := make([]int64, 0, n)
	for _, rook := range rooks {
		rows = append(rows, rook[0])
		columns = append(columns, rook[1])
	}
	return spread(rows, n) + spread(columns, n)
}

var seed int64 = 3189

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	var boards [][][2]int64
	for b := 0; b < 200; b++ {
		taken := map[int64]bool{}
		var rooks [][2]int64
		for len(rooks) < 500 {
			r := nextRandom() * 32768
			cell := (r + nextRandom()) % 250000
			if !taken[cell] {
				taken[cell] = true
				rooks = append(rooks, [2]int64{cell / 500, cell % 500})
			}
		}
		boards = append(boards, rooks)
	}
	var total, check int64
	for round := 0; round < 200; round++ {
		for _, rooks := range boards {
			moves := minMoves(rooks)
			total += moves
			check = (check*31 + moves) % 1000000007
		}
	}
	fmt.Printf("200 boards of 500 rooks, 200 rounds: moves sum %d, checksum %d\n", total, check)
}
