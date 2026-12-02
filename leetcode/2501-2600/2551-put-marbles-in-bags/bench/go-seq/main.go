// LeetCode #2551 bench, Go: the ★ arm (the neighbour sums sorted, the
// k - 1 largest less the k - 1 smallest) over 5 arrays of 100000
// weights, 10 passes.
package main

import (
	"fmt"
	"slices"
)

var seed int64 = 2551

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wideRandom() int64 {
	a := nextRandom()
	return a*32768 + nextRandom()
}

func putMarbles(weights []int64, k int64) int64 {
	pairs := make([]int64, 0, len(weights))
	for i := 0; i+1 < len(weights); i++ {
		pairs = append(pairs, weights[i]+weights[i+1])
	}
	slices.Sort(pairs)
	m := int64(len(pairs))
	var diff int64
	for c := int64(0); c < k-1; c++ {
		diff += pairs[m-1-c] - pairs[c]
	}
	return diff
}

func main() {
	arrays := make([][]int64, 5)
	for a := range arrays {
		arrays[a] = make([]int64, 100000)
		for i := range arrays[a] {
			arrays[a][i] = wideRandom()%1000000000 + 1
		}
	}
	n := int64(len(arrays))
	var check int64
	for pass := int64(0); pass < 10; pass++ {
		start := check % n
		k := pass*9973 + 1
		for i := int64(0); i < n; i++ {
			a := putMarbles(arrays[(start+i)%n], k)
			check = (check*31 + a%1000000007 + pass) % 1000000007
		}
	}
	fmt.Printf("10 passes over 5 arrays of 100000 weights: checksum %d\n", check)
}
