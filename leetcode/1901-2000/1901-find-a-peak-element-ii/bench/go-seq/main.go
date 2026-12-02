// LeetCode #1901: Find a Peak Element II --
// the bench in Go: the ★ arm over 100000 calls on 20 grids of 500 by 500,
// each row 200 above the one before it or, in every second grid, below it,
// built once, each call's grid drawn from the checksum so far.
package main

import "fmt"

func findPeakGrid(mat [][]int64) []int64 {
	lo, hi := 0, len(mat)-1
	for {
		mid := (lo + hi) / 2
		row := mat[mid]
		j := 0
		for k := 1; k < len(row); k++ {
			if row[k] > row[j] {
				j = k
			}
		}
		if mid > lo && mat[mid-1][j] > row[j] {
			hi = mid - 1
		} else if mid < hi && mat[mid+1][j] > row[j] {
			lo = mid + 1
		} else {
			return []int64{int64(mid), int64(j)}
		}
	}
}

var seed int64 = 1901

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	grids := make([][][]int64, 20)
	for g := range grids {
		mat := make([][]int64, 500)
		for i := range mat {
			row := make([]int64, 500)
			base := int64(i) * 200
			if g%2 == 1 {
				base = int64(499-i) * 200
			}
			for j := range row {
				v := base + 1 + nextRandom()%199
				for (i > 0 && mat[i-1][j] == v) || (j > 0 && row[j-1] == v) {
					v = base + 1 + nextRandom()%199
				}
				row[j] = v
			}
			mat[i] = row
		}
		grids[g] = mat
	}
	var check int64
	for call := int64(0); call < 100000; call++ {
		p := findPeakGrid(grids[(check*7+call)%20])
		check = (check*31 + p[0]*500 + p[1]) % 1000000007
	}
	fmt.Printf("100000 calls: checksum %d\n", check)
}
