// LeetCode #2915: Length of the Longest Subsequence That Sums to Target
// -- the bench's Go mirror (see ../longest.kara).
package main

import "fmt"

var seed int64 = 2915

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func lengthOfLongestSubsequence(nums []int64, target int64) int64 {
	best := make([]int64, target+1)
	for s := range best {
		best[s] = -1
	}
	best[0] = 0
	for _, x := range nums {
		for s := target; s >= x; s-- {
			if best[s-x] >= 0 && best[s-x]+1 > best[s] {
				best[s] = best[s-x] + 1
			}
		}
	}
	return best[target]
}

func main() {
	const count, rounds, n = 40, 5, 1000
	nums := make([][]int64, count)
	targets := make([]int64, count)
	for c := 0; c < count; c++ {
		top := 1 + nextRandom()%200
		nums[c] = make([]int64, n)
		for i := range nums[c] {
			nums[c][i] = 1 + nextRandom()%top
		}
		targets[c] = 500 + nextRandom()%501
	}
	var total, check int64
	for round := int64(0); round < rounds; round++ {
		for c := 0; c < count; c++ {
			longest := lengthOfLongestSubsequence(nums[c], targets[c])
			total += longest
			check = (check*31 + longest + 1 + round) % 1000000007
		}
	}
	fmt.Printf("%d cases of %d numbers, %d rounds: lengths total %d, checksum %d\n", count, n, rounds, total, check)
}
