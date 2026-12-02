// LeetCode #1887: Reduction Operations to Make the Array Elements Equal -- the
// bench in Go: the same ★ algorithm and workload as reduction_operations.kara.
package main

import (
	"fmt"
	"slices"
)

func reductionOperations(nums []int64) int64 {
	sorted := slices.Clone(nums)
	slices.Sort(sorted)
	var below, ops int64
	for i := 1; i < len(sorted); i++ {
		if sorted[i] != sorted[i-1] {
			below++
		}
		ops += below
	}
	return ops
}

var seed int64 = 1887

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	cases := make([][]int64, 20)
	for c := range cases {
		cases[c] = make([]int64, 50000)
		for i := range cases[c] {
			cases[c][i] = 1 + nextRandom()%50000
		}
	}
	var check int64
	for call := int64(0); call < 300; call++ {
		nums := cases[(check*7+call)%20]
		check = (check*31 + reductionOperations(nums)) % 1000000007
	}
	fmt.Printf("300 calls: checksum %d\n", check)
}
