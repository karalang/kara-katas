// LeetCode #3095 bench -- the ★ arm's mirror: a sliding window counting,
// for each of 30 bits, how many of its values hold it.
package main

import "fmt"

func orOf(bits *[30]int64) int64 {
	var out int64
	for b := 0; b < 30; b++ {
		if bits[b] > 0 {
			out += 1 << b
		}
	}
	return out
}

func minimumSubarrayLength(nums []int64, k int64) int64 {
	var bits [30]int64
	best := int64(-1)
	left := 0
	for right := range nums {
		for b := 0; b < 30; b++ {
			bits[b] += (nums[right] >> b) & 1
		}
		for left <= right && orOf(&bits) >= k {
			length := int64(right - left + 1)
			if best < 0 || length < best {
				best = length
			}
			for b := 0; b < 30; b++ {
				bits[b] -= (nums[left] >> b) & 1
			}
			left++
		}
	}
	return best
}

var seed int64 = 3095

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, size := 2, 200000
	cases := make([][]int64, count)
	for c := range cases {
		nums := make([]int64, size)
		for j := range nums {
			// each of 20 bits held with chance 1/16
			var v int64
			for b := 0; b < 20; b++ {
				if nextRandom()%16 == 0 {
					v += 1 << b
				}
			}
			nums[j] = v
		}
		cases[c] = nums
	}
	var check int64
	for i, nums := range cases {
		k := int64(1<<20) - 1 - 4096*int64(i)
		check = (check*31 + minimumSubarrayLength(nums, k) + 1) % 1000000007
	}
	fmt.Printf("%d arrays of %d values: checksum %d\n", count, size, check)
}
