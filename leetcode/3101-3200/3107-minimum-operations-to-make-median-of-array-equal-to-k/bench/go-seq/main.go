// LeetCode #3107 bench -- the ★ arm's mirror: sorted, the median at n / 2
// rises to k with every value above it still below k, or falls to k
// with every value below it still above k.
package main

import (
	"fmt"
	"sort"
)

func minOperationsToMakeMedianK(nums []int64, k int64) int64 {
	sorted := append([]int64(nil), nums...)
	sort.Slice(sorted, func(a, b int) bool { return sorted[a] < sorted[b] })
	middle := len(sorted) / 2
	ops := int64(0)
	if sorted[middle] < k {
		for i := middle; i < len(sorted) && sorted[i] < k; i++ {
			ops += k - sorted[i]
		}
	} else {
		for i := middle; i >= 0 && sorted[i] > k; i-- {
			ops += sorted[i] - k
		}
	}
	return ops
}

var seed int64 = 3107

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, size := 20, 200000
	cases := make([][]int64, 0, count)
	for c := 0; c < count; c++ {
		nums := make([]int64, size)
		for j := range nums {
			high := nextRandom()
			low := nextRandom()
			nums[j] = 1 + (high*32768+low)%1000000000
		}
		cases = append(cases, nums)
	}
	check := int64(0)
	for r, nums := range cases {
		// k a tenth of the way up, at the middle, and nine tenths up
		for _, k := range []int64{100000000 + int64(r), 500000000 + int64(r), 900000000 + int64(r)} {
			check = (check*31 + minOperationsToMakeMedianK(nums, k)) % 1000000007
		}
	}
	fmt.Printf("%d arrays of %d values, 3 targets each: checksum %d\n", count, size, check)
}
