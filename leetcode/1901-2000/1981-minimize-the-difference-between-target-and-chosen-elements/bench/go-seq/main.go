// LeetCode #1981 bench: ten 30 x 30 matrices of values from 1 to 70, each
// with a target from 1 to 800, drawn once; then 300 calls of the ★ arm,
// each on the matrix the checksum so far picks.
package main

import (
	"fmt"
	"math"
)

// the sums reachable with one value from each row so far, as a list of
// flags up to the largest possible sum, 70 rows of 70; each row's flags
// made from the last row's, every reachable sum plus every value
func minimizeTheDifference(mat [][]int64, target int64) int64 {
	const most = 70 * 70
	reach := make([]bool, most+1)
	reach[0] = true
	for _, row := range mat {
		next := make([]bool, most+1)
		for s := 0; s <= most; s++ {
			if reach[s] {
				for _, v := range row {
					if s+int(v) <= most {
						next[s+int(v)] = true
					}
				}
			}
		}
		reach = next
	}
	best := int64(math.MaxInt64)
	for s := 0; s <= most; s++ {
		if reach[s] {
			d := int64(s) - target
			if d < 0 {
				d = -d
			}
			best = min(best, d)
		}
	}
	return best
}

var seed int64 = 1981

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	mats := make([][][]int64, 10)
	targets := make([]int64, 10)
	for k := range mats {
		mat := make([][]int64, 30)
		for r := range mat {
			mat[r] = make([]int64, 30)
			for c := range mat[r] {
				mat[r][c] = 1 + nextRandom()%70
			}
		}
		mats[k] = mat
		targets[k] = 1 + nextRandom()%800
	}
	var check int64
	for i := 0; i < 300; i++ {
		k := check % 10
		check = (check*31 + minimizeTheDifference(mats[k], targets[k]) + 1) % 1000000007
	}
	fmt.Printf("300 calls: checksum %d\n", check)
}
