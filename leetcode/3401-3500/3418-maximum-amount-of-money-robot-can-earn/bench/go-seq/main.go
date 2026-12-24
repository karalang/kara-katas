// LeetCode #3418 bench -- Go: the star arm
// (rolling-row DP with three neutralization layers)
// on 5 grids from the LCG, each 500x500 (the
// constraint maximum) with values in -1000..1000.
// The checksum folds in each answer. Generation is
// inside the timed region.
package main

import "fmt"

func maximumAmount(coins [][]int64) int64 {
	if len(coins) == 0 || len(coins[0]) == 0 {
		return 0
	}
	m := len(coins)
	n := len(coins[0])
	neg := int64(-1000000000)
	prev := make([][3]int64, n)
	for j := range prev {
		prev[j] = [3]int64{neg, neg, neg}
	}
	for i := 0; i < m; i++ {
		cur := make([][3]int64, n)
		for j := range cur {
			cur[j] = [3]int64{neg, neg, neg}
		}
		for j := 0; j < n; j++ {
			v := coins[i][j]
			for k := 0; k < 3; k++ {
				best := neg
				bestPrevLayer := neg
				if i == 0 && j == 0 {
					best = 0
					bestPrevLayer = 0
				} else {
					if i > 0 {
						if prev[j][k] > best {
							best = prev[j][k]
						}
						if k > 0 && prev[j][k-1] > bestPrevLayer {
							bestPrevLayer = prev[j][k-1]
						}
					}
					if j > 0 {
						if cur[j-1][k] > best {
							best = cur[j-1][k]
						}
						if k > 0 && cur[j-1][k-1] > bestPrevLayer {
							bestPrevLayer = cur[j-1][k-1]
						}
					}
				}
				cand := best + v
				if v < 0 && k > 0 && bestPrevLayer > cand {
					cand = bestPrevLayer
				}
				cur[j][k] = cand
			}
		}
		prev = cur
	}
	return prev[n-1][2]
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3418
	var check int64
	for q := 0; q < 5; q++ {
		grid := make([][]int64, 0, 500)
		for i := 0; i < 500; i++ {
			row := make([]int64, 0, 500)
			for j := 0; j < 500; j++ {
				row = append(row, nextRandom(&seed)%2001-1000)
			}
			grid = append(grid, row)
		}
		got := maximumAmount(grid)
		check = ((check*131+got)%1000000007 + 1000000007) % 1000000007
	}
	fmt.Printf("5 queries: checksum %d\n", check)
}
