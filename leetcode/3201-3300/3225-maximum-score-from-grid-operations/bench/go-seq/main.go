// LeetCode #3225 -- each column ends up black down to some height, and a
// white cell scores when a neighbouring column is black at its row, so
// column j scores its cells from its own height down to the taller of
// its neighbours. Read that as the larger of two runs, one paid by the
// left neighbour and one by the right, and keep one of them: a column
// at height h is open while it has not been paid from the left, and
// paid once it has, and only an open column takes the run its right
// neighbour pays. One step per pair of neighbouring heights. O(n^3)
package main

import "fmt"

func maximumScore(grid [][]int64) int64 {
	n := len(grid)
	above := make([][]int64, n)
	for j := 0; j < n; j++ {
		above[j] = make([]int64, n+1)
		for i := 0; i < n; i++ {
			above[j][i+1] = above[j][i] + grid[i][j]
		}
	}
	open := make([]int64, n+1)
	paid := make([]int64, n+1)
	for j := 0; j < n-1; j++ {
		nextOpen := make([]int64, n+1)
		nextPaid := make([]int64, n+1)
		for next := 0; next <= n; next++ {
			for h := 0; h <= n; h++ {
				if next > h {
					right := above[j][next] - above[j][h]
					nextOpen[next] = max(nextOpen[next], open[h]+right, paid[h])
				} else {
					left := above[j+1][h] - above[j+1][next]
					before := max(open[h], paid[h])
					nextPaid[next] = max(nextPaid[next], before+left)
					nextOpen[next] = max(nextOpen[next], before)
				}
			}
		}
		open = nextOpen
		paid = nextPaid
	}
	var best int64
	for h := 0; h <= n; h++ {
		best = max(best, open[h], paid[h])
	}
	return best
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func draw(top int64, seed *int64) int64 {
	a := nextRandom(seed)
	return (a*32768 + nextRandom(seed)) % (top + 1)
}

func main() {
	seed := int64(3225)
	grids := make([][][]int64, 0, 8)
	for g := 0; g < 8; g++ {
		grid := make([][]int64, 100)
		for i := range grid {
			grid[i] = make([]int64, 100)
			for j := range grid[i] {
				grid[i][j] = draw(1000000000, &seed)
			}
		}
		grids = append(grids, grid)
	}
	var total, check int64
	for r := 0; r < 3; r++ {
		for _, grid := range grids {
			score := maximumScore(grid)
			total += score
			check = (check*31 + score) % 1000000007
		}
	}
	fmt.Printf("8 grids of 100 x 100, 3 rounds: score sum %d, checksum %d\n", total, check)
}
