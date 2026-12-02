// LeetCode #3075 bench -- the ★ arm: the happiest k, chosen happiest
// first, each worth its happiness less its turn and never below 0.
package main

import (
	"fmt"
	"sort"
)

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func maximumHappinessSum(happiness []int64, k int64) int64 {
	sorted := append([]int64(nil), happiness...)
	sort.Slice(sorted, func(i, j int) bool { return sorted[i] > sorted[j] })
	var sum int64
	for i := int64(0); i < k; i++ {
		if worth := sorted[i] - i; worth > 0 {
			sum += worth
		}
	}
	return sum
}

func main() {
	count, size, rounds := 20, int64(200000), 4
	seed := int64(3075)
	values := make([][]int64, count)
	ks := make([]int64, count)
	for c := 0; c < count; c++ {
		values[c] = make([]int64, size)
		for i := range values[c] {
			hi := nextRandom(&seed)
			lo := nextRandom(&seed)
			values[c][i] = 1 + (hi*32768+lo)%100000000
		}
		ks[c] = 1 + nextRandom(&seed)%size
	}
	var check int64
	for round := 0; round < rounds; round++ {
		for c := 0; c < count; c++ {
			check = (check*31 + maximumHappinessSum(values[c], ks[c])%1000000007 + int64(round)) % 1000000007
		}
	}
	fmt.Printf("%d cases of %d children, %d rounds: checksum %d\n", count, size, rounds, check)
}
