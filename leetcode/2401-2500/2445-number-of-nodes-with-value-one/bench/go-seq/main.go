// LeetCode #2445 bench -- Go: the star arm (parity to the
// root) on 200 random cases from the LCG: 1..100000 nodes and 1..100000 queries each.
package main

import "fmt"

func countFrom(v, parity, n int64, flip []int64) int64 {
	here := parity ^ flip[v]
	total := here
	if 2*v <= n {
		total += countFrom(2*v, here, n, flip)
	}
	if 2*v+1 <= n {
		total += countFrom(2*v+1, here, n, flip)
	}
	return total
}

func numberOfNodes(n int64, queries []int64) int64 {
	flip := make([]int64, n+1)
	for _, q := range queries {
		flip[q] ^= 1
	}
	return countFrom(1, 0, n, flip)
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 2445
	var check int64
	for c := 0; c < 200; c++ {
		n := 1 + nextRandom(&seed)%100000
		qlen := 1 + nextRandom(&seed)%100000
		var queries []int64
		for i := int64(0); i < qlen; i++ {
			queries = append(queries, 1+nextRandom(&seed)%n)
		}
		got := numberOfNodes(n, queries)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("200 random cases: checksum %d\n", check)
}
