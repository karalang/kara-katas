// LeetCode #1996: The Number of Weak Characters in the Game -- bench, the
// ★ arm in Go
package main

import (
	"fmt"
	"slices"
)

func numberOfWeakCharacters(properties [][]int64) int64 {
	sorted := make([][]int64, len(properties))
	for i, p := range properties {
		sorted[i] = []int64{p[0], p[1]}
	}
	slices.SortFunc(sorted, func(p, q []int64) int {
		if p[0] != q[0] {
			if p[0] > q[0] {
				return -1
			}
			return 1
		}
		if p[1] < q[1] {
			return -1
		} else if p[1] > q[1] {
			return 1
		}
		return 0
	})
	var most, weak int64
	for _, p := range sorted {
		if p[1] < most {
			weak++
		}
		if p[1] > most {
			most = p[1]
		}
	}
	return weak
}

var seed int64 = 1996

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	lists := make([][][]int64, 10)
	for t := range lists {
		lists[t] = make([][]int64, 100000)
		for i := range lists[t] {
			a := 1 + nextRandom()%100000
			d := 1 + nextRandom()%100000
			lists[t][i] = []int64{a, d}
		}
	}
	var check int64
	for r := 0; r < 40; r++ {
		check = (check*31 + numberOfWeakCharacters(lists[check%10])) % 1000000007
	}
	fmt.Printf("40 calls: checksum %d\n", check)
}
