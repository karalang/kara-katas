// LeetCode #3283 -- the bench, in Go, the same as pawns.kara: knight
// distances by breadth-first search from every pawn and the start, then
// the game over the set of pawns taken and the pawn the knight stands on,
// Alice taking the longest and Bob the shortest, remembered in a table.
package main

import (
	"fmt"
	"math"
	"math/bits"
)

var stepX = [8]int64{1, 2, 2, 1, -1, -2, -2, -1}
var stepY = [8]int64{2, 1, -1, -2, -2, -1, 1, 2}

func knightDistances(x, y int64) []int64 {
	distance := make([]int64, 2500)
	for i := range distance {
		distance[i] = -1
	}
	distance[x*50+y] = 0
	queue := [][2]int64{{x, y}}
	for head := 0; head < len(queue); head++ {
		cx, cy := queue[head][0], queue[head][1]
		for s := 0; s < 8; s++ {
			nx, ny := cx+stepX[s], cy+stepY[s]
			if nx >= 0 && nx < 50 && ny >= 0 && ny < 50 && distance[nx*50+ny] < 0 {
				distance[nx*50+ny] = distance[cx*50+cy] + 1
				queue = append(queue, [2]int64{nx, ny})
			}
		}
	}
	return distance
}

func play(mask, at int64, gap [][]int64, memo [][]int64) int64 {
	n := int64(len(gap) - 1)
	if mask == (1<<n)-1 {
		return 0
	}
	if memo[mask][at] >= 0 {
		return memo[mask][at]
	}
	alice := bits.OnesCount64(uint64(mask))%2 == 0
	var best int64
	if !alice {
		best = math.MaxInt64
	}
	for next := int64(0); next < n; next++ {
		if mask>>next&1 == 0 {
			total := gap[at][next] + play(mask|1<<next, next, gap, memo)
			if alice {
				best = max(best, total)
			} else {
				best = min(best, total)
			}
		}
	}
	memo[mask][at] = best
	return best
}

func maxMoves(kx, ky int64, positions [][]int64) int64 {
	n := len(positions)
	points := make([][2]int64, 0, n+1)
	for _, p := range positions {
		points = append(points, [2]int64{p[0], p[1]})
	}
	points = append(points, [2]int64{kx, ky})
	gap := make([][]int64, 0, n+1)
	for _, pt := range points {
		distance := knightDistances(pt[0], pt[1])
		row := make([]int64, 0, n+1)
		for _, q := range points {
			row = append(row, distance[q[0]*50+q[1]])
		}
		gap = append(gap, row)
	}
	memo := make([][]int64, 1<<n)
	for i := range memo {
		memo[i] = make([]int64, n+1)
		for j := range memo[i] {
			memo[i][j] = -1
		}
	}
	return play(0, int64(n), gap, memo)
}

var seed int64

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func pawnsOf(count int, kx, ky int64) [][]int64 {
	taken := make([]bool, 2500)
	taken[kx*50+ky] = true
	pawns := [][]int64{}
	for len(pawns) < count {
		cell := nextRandom() % 2500
		if !taken[cell] {
			taken[cell] = true
			pawns = append(pawns, []int64{cell / 50, cell % 50})
		}
	}
	return pawns
}

type board struct {
	kx, ky int64
	pawns  [][]int64
}

func main() {
	// 6 boards of 15 pawns, the constraints' most, with the knight placed
	// at random, all drawn before any is answered
	seed = 3283
	boards := []board{}
	for i := 0; i < 6; i++ {
		kx := nextRandom() % 50
		ky := nextRandom() % 50
		boards = append(boards, board{kx, ky, pawnsOf(15, kx, ky)})
	}
	var total, check int64
	for _, b := range boards {
		moves := maxMoves(b.kx, b.ky, b.pawns)
		total += moves
		check = (check*31 + moves) % 1000000007
	}
	fmt.Printf("6 boards of 15 pawns: move sum %d, checksum %d\n", total, check)
}
