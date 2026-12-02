// LeetCode #3086 bench -- the ★ arm's mirror: the run of up to 3 and the
// made ones, or every change used and the best window by prefix sums.
package main

import "fmt"

func minimumMoves(nums []int64, k, maxChanges int64) int64 {
	var run, longest int64
	ones := []int64{}
	for i, x := range nums {
		if x == 1 {
			run++
			ones = append(ones, int64(i))
		} else {
			run = 0
		}
		longest = max(longest, run)
	}
	near := min(longest, 3, k)
	if near+maxChanges >= k {
		return max(near-1, 0) + 2*(k-near)
	}
	need := int(k - maxChanges)
	prefix := make([]int64, len(ones)+1)
	for i, p := range ones {
		prefix[i+1] = prefix[i] + p
	}
	best := int64(1<<63 - 1)
	for l := 0; l < len(ones)-need+1; l++ {
		r := l + need
		m := l + need/2
		left := ones[m]*int64(m-l) - (prefix[m] - prefix[l])
		right := (prefix[r] - prefix[m+1]) - ones[m]*int64(r-m-1)
		best = min(best, left+right)
	}
	return best + 2*maxChanges
}

var seed int64 = 3086

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, size, rounds := 8, 400000, 3
	cases := make([][]int64, count)
	for c := range cases {
		nums := make([]int64, size)
		for j := range nums {
			if nextRandom()%2 == 0 {
				nums[j] = 1
			}
		}
		cases[c] = nums
	}
	var check int64
	for round := 0; round < rounds; round++ {
		for i, nums := range cases {
			k := int64(1000*(round+1) + 37*i)
			changes := int64(10*i + round)
			check = (check*31 + minimumMoves(nums, k, changes)%1000000007) % 1000000007
		}
	}
	fmt.Printf("%d arrays of %d places, %d rounds: checksum %d\n", count, size, rounds, check)
}
