// LeetCode #3010: Divide an Array Into Subarrays With Minimum Cost I --
// the bench twin of cost.kara: nums[0] and the two smallest values after
// it, kept in one pass as the smallest and the runner-up.
package main

import (
	"fmt"
	"math"
)

func minimumCost(nums []int64) int64 {
	smallest, runnerUp := int64(math.MaxInt64), int64(math.MaxInt64)
	for _, x := range nums[1:] {
		if x < smallest {
			runnerUp = smallest
			smallest = x
		} else if x < runnerUp {
			runnerUp = x
		}
	}
	return nums[0] + smallest + runnerUp
}

var seed int64 = 3010

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, rounds := 200000, int64(10)
	cases := make([][]int64, count)
	for c := range cases {
		nums := make([]int64, 50)
		for i := range nums {
			nums[i] = 1 + nextRandom()%50
		}
		cases[c] = nums
	}
	check := int64(0)
	for round := int64(0); round < rounds; round++ {
		for _, nums := range cases {
			check = (check*31 + minimumCost(nums) + round) % 1000000007
		}
	}
	fmt.Printf("%d arrays of 50 values, %d rounds: checksum %d\n", count, rounds, check)
}
