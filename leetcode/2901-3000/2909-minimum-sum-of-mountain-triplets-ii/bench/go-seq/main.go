// LeetCode #2909: Minimum Sum of Mountain Triplets II -- the bench's Go
// mirror (see ../mountain.kara).
package main

import (
	"fmt"
	"math"
)

var seed int64 = 2909

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func minimumSum(nums []int64) int64 {
	n := len(nums)
	after := make([]int64, n)
	after[n-1] = math.MaxInt64
	for k := n - 2; k >= 0; k-- {
		after[k] = min(after[k+1], nums[k+1])
	}
	before := nums[0]
	var best int64 = math.MaxInt64
	for j := 1; j < n-1; j++ {
		if before < nums[j] && after[j] < nums[j] {
			best = min(best, before+nums[j]+after[j])
		}
		before = min(before, nums[j])
	}
	if best == math.MaxInt64 {
		return -1
	}
	return best
}

func main() {
	const count, rounds, n = 100, 5, 100000
	cases := make([][]int64, 0, count)
	for c := 0; c < count; c++ {
		a := nextRandom()
		top := 1 + (a*32768+nextRandom())%100000000
		nums := make([]int64, n)
		for i := range nums {
			b := nextRandom()
			nums[i] = 1 + (b*32768+nextRandom())%top
		}
		cases = append(cases, nums)
	}
	var total, check int64
	for round := int64(0); round < rounds; round++ {
		for _, nums := range cases {
			best := minimumSum(nums)
			total += best
			check = (check*31 + best + 1 + round) % 1000000007
		}
	}
	fmt.Printf("%d cases of %d, %d rounds: sums total %d, checksum %d\n", count, n, rounds, total, check)
}
