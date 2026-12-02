// LeetCode #2958: Length of Longest Subarray With at Most K Frequency --
// Go mirror of good.kara (★): a sliding window with a map of counts, the
// left end moving in while the newest number is over k.
package main

import "fmt"

func maxSubarrayLength(nums []int64, k int64) int64 {
	counts := map[int64]int64{}
	var left, best int64
	for right := int64(0); right < int64(len(nums)); right++ {
		x := nums[right]
		counts[x]++
		for counts[x] > k {
			counts[nums[left]]--
			left++
		}
		best = max(best, right-left+1)
	}
	return best
}

var seed int64 = 2958

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	const count, rounds = 60, 3
	cases := make([][]int64, count)
	ks := make([]int64, count)
	for c := range cases {
		cases[c] = make([]int64, 100000)
		for i := range cases[c] {
			cases[c][i] = 1 + nextRandom()%1000
		}
		ks[c] = 1 + nextRandom()%5
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for c := range cases {
			check = (check*31 + maxSubarrayLength(cases[c], ks[c]) + round) % 1000000007
		}
	}
	fmt.Printf("%d arrays of 100000 numbers, %d rounds: checksum %d\n", count, rounds, check)
}
