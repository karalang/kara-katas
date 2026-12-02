// LeetCode #2611: Mice and Cheese -- the ★ arm in Go, benched: every
// cheese to the second mouse, the k largest gains moved to the first, and
// the same workload as cheese.kara.
package main

import (
	"fmt"
	"sort"
)

func miceAndCheese(reward1, reward2 []int64, k int64) int64 {
	gains := make([]int64, len(reward1))
	var total int64
	for i := range reward1 {
		total += reward2[i]
		gains[i] = reward1[i] - reward2[i]
	}
	sort.Slice(gains, func(a, b int) bool { return gains[a] < gains[b] })
	for j := int64(0); j < k; j++ {
		total += gains[int64(len(gains))-1-j]
	}
	return total
}

var seed int64 = 2611

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	const n = 100000
	reward1 := make([]int64, n)
	reward2 := make([]int64, n)
	for i := range reward1 {
		reward1[i] = nextRandom()%1000 + 1
	}
	for i := range reward2 {
		reward2[i] = nextRandom()%1000 + 1
	}
	var check int64
	for pass := int64(0); pass < 100; pass++ {
		for r := 0; r < 10; r++ {
			hi := nextRandom()
			i := (hi*32768 + nextRandom()) % n
			reward1[i] = nextRandom()%1000 + 1
			reward2[i] = nextRandom()%1000 + 1
		}
		hi := nextRandom()
		k := (hi*32768 + nextRandom()) % (n + 1)
		check = (check*31 + miceAndCheese(reward1, reward2, k) + pass) % 1000000007
	}
	fmt.Printf("100 passes over 100000 cheeses: checksum %d\n", check)
}
