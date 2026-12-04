// LeetCode #1389 bench -- Go: the ★ arm: each value put in at its index
// with slices.Insert, which moves the values after it up one.
package main

import (
	"fmt"
	"slices"
)

func createTargetArray(nums, index []int32) []int32 {
	target := []int32{}
	for i := range nums {
		target = slices.Insert(target, int(index[i]), nums[i])
	}
	return target
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	const n = 100
	seed := int64(1389)
	nums := make([]int32, n)
	index := make([]int32, n)
	for i := int64(0); i < n; i++ {
		nums[i] = int32(nextRandom(&seed) % 101)
		index[i] = int32(nextRandom(&seed) % (i + 1))
	}
	check := int64(0)
	for round := 0; round < 400000; round++ {
		seed = (seed + check) % 2147483648
		i := nextRandom(&seed) % n
		nums[i] = int32(nextRandom(&seed) % 101)
		index[i] = int32(nextRandom(&seed) % (i + 1))
		target := createTargetArray(nums, index)
		check = (check*131 + int64(target[i]) + 7*int64(target[n-1-i])) % 1000000007
	}
	fmt.Printf("400000 rounds over 100 values: checksum %d\n", check)
}
