// LeetCode #1931: Painting a Grid With Three Different Colors -- bench: the
// ★ arm, 480 calls of 4 or 5 rows and 500 to 1000 columns
package main

import "fmt"

const mod = 1000000007

func columns(m int64) [][]int64 {
	out := [][]int64{}
	total := int64(1)
	for i := int64(0); i < m; i++ {
		total *= 3
	}
	for code := int64(0); code < total; code++ {
		cells := []int64{}
		rest := code
		for i := int64(0); i < m; i++ {
			cells = append(cells, rest%3)
			rest /= 3
		}
		ok := true
		for r := 1; r < int(m); r++ {
			if cells[r] == cells[r-1] {
				ok = false
			}
		}
		if ok {
			out = append(out, cells)
		}
	}
	return out
}

func colorTheGrid(m, n int64) int64 {
	cols := columns(m)
	k := len(cols)
	fits := make([][]bool, k)
	for a := 0; a < k; a++ {
		fits[a] = make([]bool, k)
		for b := 0; b < k; b++ {
			ok := true
			for r := 0; r < int(m); r++ {
				if cols[a][r] == cols[b][r] {
					ok = false
				}
			}
			fits[a][b] = ok
		}
	}
	ways := make([]int64, k)
	for a := range ways {
		ways[a] = 1
	}
	for c := int64(1); c < n; c++ {
		next := make([]int64, k)
		for a := 0; a < k; a++ {
			for b := 0; b < k; b++ {
				if fits[a][b] {
					next[b] = (next[b] + ways[a]) % mod
				}
			}
		}
		ways = next
	}
	sum := int64(0)
	for _, w := range ways {
		sum = (sum + w) % mod
	}
	return sum
}

func main() {
	check := int64(0)
	for i := int64(0); i < 480; i++ {
		m := 4 + (check+i)%2
		n := 500 + (check+7*i)%501
		check = (check*31 + colorTheGrid(m, n)) % 1000000007
	}
	fmt.Printf("480 calls: checksum %d\n", check)
}
