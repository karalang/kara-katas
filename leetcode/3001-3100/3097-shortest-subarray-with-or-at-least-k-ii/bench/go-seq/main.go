// LeetCode #3097 bench -- the ★ arm's mirror: the ORs of every subarray
// ending at j kept in place, the walk left stopping at the first that
// already holds the new value's bits.
package main

import "fmt"

func minimumSubarrayLength(nums []int64, k int64) int64 {
	ors := append([]int64(nil), nums...)
	best := int64(-1)
	for j := 0; j < len(ors); j++ {
		x := ors[j]
		if x >= k {
			return 1
		}
		i := j
		for i > 0 {
			i--
			if ors[i]|x == ors[i] {
				break
			}
			ors[i] |= x
			length := int64(j - i + 1)
			if ors[i] >= k && (best < 0 || length < best) {
				best = length
			}
		}
	}
	return best
}

var seed int64 = 3097

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, size := 8, 200000
	cases := make([][]int64, 0, count)
	for c := 0; c < count; c++ {
		// one of 30 bits in each value, and a second with chance 1/4
		nums := make([]int64, 0, size)
		for j := 0; j < size; j++ {
			v := int64(1) << (nextRandom() % 30)
			if nextRandom()%4 == 0 {
				v |= int64(1) << (nextRandom() % 30)
			}
			nums = append(nums, v)
		}
		cases = append(cases, nums)
	}
	check := int64(0)
	for i, nums := range cases {
		k := int64(1)<<30 - 1 - 1000*int64(i)
		check = (check*31 + minimumSubarrayLength(nums, k) + 1) % 1000000007
	}
	fmt.Printf("%d arrays of %d values: checksum %d\n", count, size, check)
}
