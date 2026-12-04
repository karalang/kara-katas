// LeetCode #3381 -- the bench in Go, the ★ arm: a subarray is the
// difference of two prefix sums, and its length divides by k exactly when
// the two prefixes leave the same remainder by k; walking the prefix sums,
// each takes away the least prefix sum seen before at its remainder, kept
// one per remainder with a flag for none yet.
package main

import (
	"fmt"
	"math"
)

func maxSubarraySum(nums []int64, k int64) int64 {
	least := make([]int64, k)
	seen := make([]bool, k)
	least[0] = 0
	seen[0] = true
	var prefix int64
	best := int64(math.MinInt64)
	for i, x := range nums {
		prefix += x
		r := (int64(i) + 1) % k
		if seen[r] {
			if prefix-least[r] > best {
				best = prefix - least[r]
			}
			if prefix < least[r] {
				least[r] = prefix
			}
		} else {
			least[r] = prefix
			seen[r] = true
		}
	}
	return best
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

// a value from -top to top, three draws since a draw is less than 32768
func value(seed *int64, top int64) int64 {
	a := nextRandom(seed)
	b := nextRandom(seed)
	c := nextRandom(seed)
	return ((a*32768+b)*32768+c)%(2*top+1) - top
}

func main() {
	// 2 * 10^5 values from -10^9 to 10^9, the constraints' most, drawn
	// once; then 130 rounds, the r-th setting one value anew and answering
	// with k = 1 + 7919 r % 1000
	seed := int64(3381)
	n := int64(200000)
	nums := make([]int64, n)
	for i := range nums {
		nums[i] = value(&seed, 1000000000)
	}
	var total, check int64
	for r := int64(0); r < 130; r++ {
		nums[r*104729%n] = value(&seed, 1000000000)
		got := maxSubarraySum(nums, 1+7919*r%1000)
		total += got
		check = (check*31 + got%1000000007 + 1000000007) % 1000000007
	}
	fmt.Printf("130 rounds over 200000 values: sum %d, checksum %d\n", total, check)
}
