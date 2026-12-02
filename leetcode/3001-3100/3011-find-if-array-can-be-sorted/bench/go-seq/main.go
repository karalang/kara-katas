// LeetCode #3011: Find if Array Can Be Sorted -- the bench twin of
// sortable.kara: one pass over the runs of neighbours sharing a set-bit
// count, each run's smallest checked against the previous run's largest.
package main

import (
	"fmt"
	"math/bits"
	"sort"
)

func canSortArray(nums []int64) bool {
	before, low, high := int64(0), nums[0], nums[0]
	for i := 1; i < len(nums); i++ {
		if bits.OnesCount64(uint64(nums[i])) == bits.OnesCount64(uint64(nums[i-1])) {
			if nums[i] < low {
				low = nums[i]
			}
			if nums[i] > high {
				high = nums[i]
			}
		} else {
			if low < before {
				return false
			}
			before = high
			low = nums[i]
			high = nums[i]
		}
	}
	return low >= before
}

var seed int64 = 3011

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, rounds := 100000, int64(2)
	cases := make([][]int64, count)
	for c := range cases {
		kind := c % 4
		nums := make([]int64, 100)
		for i := range nums {
			switch kind {
			case 0:
				nums[i] = int64(1) << (nextRandom() % 8)
			case 1:
				nums[i] = 1 + nextRandom()%3
			case 2:
				nums[i] = 1 + nextRandom()%8
			default:
				nums[i] = 1 + nextRandom()%255
			}
		}
		if kind == 3 {
			sort.Slice(nums, func(p, q int) bool { return nums[p] < nums[q] })
			i := nextRandom() % 100
			j := nextRandom() % 100
			nums[i], nums[j] = nums[j], nums[i]
		}
		cases[c] = nums
	}
	check := int64(0)
	for round := int64(0); round < rounds; round++ {
		for _, nums := range cases {
			v := int64(1)
			if canSortArray(nums) {
				v = 2
			}
			check = (check*31 + v + round) % 1000000007
		}
	}
	fmt.Printf("%d arrays of 100 values, %d rounds: checksum %d\n", count, rounds, check)
}
