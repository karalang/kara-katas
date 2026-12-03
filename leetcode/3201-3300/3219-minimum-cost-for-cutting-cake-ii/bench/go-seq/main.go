// Mirror of cake.kara (the ★ arm) and its bench.
package main

import (
	"fmt"
	"sort"
)

func minimumCost(m, n int64, horizontal, vertical []int64) int64 {
	rows := append([]int64(nil), horizontal...)
	cols := append([]int64(nil), vertical...)
	sort.Slice(rows, func(a, b int) bool { return rows[a] > rows[b] })
	sort.Slice(cols, func(a, b int) bool { return cols[a] > cols[b] })
	var i, j, total int64
	for i < m-1 || j < n-1 {
		if j == n-1 || (i < m-1 && rows[i] >= cols[j]) {
			total += rows[i] * (j + 1)
			i++
		} else {
			total += cols[j] * (i + 1)
			j++
		}
	}
	return total
}

var seed int64 = 3219

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func costs(count int, top int64) []int64 {
	out := make([]int64, count)
	for i := range out {
		out[i] = 1 + nextRandom()%top
	}
	return out
}

func main() {
	type cake struct{ horizontal, vertical []int64 }
	var cakes []cake
	for t := 0; t < 4; t++ {
		horizontal := costs(99999, 1000)
		vertical := costs(99999, 1000)
		cakes = append(cakes, cake{horizontal, vertical})
	}
	var total, check int64
	for round := 0; round < 10; round++ {
		for _, c := range cakes {
			cost := minimumCost(100000, 100000, c.horizontal, c.vertical)
			total += cost
			check = (check*31 + cost) % 1000000007
		}
	}
	fmt.Printf("4 cakes of 100000 x 100000, 10 rounds: cost sum %d, checksum %d\n", total, check)
}
