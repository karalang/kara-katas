// LeetCode #3034: Number of Subarrays That Match a Pattern I -- the
// bench twin of pattern.kara: every start tried, and each step of the
// pattern checked against the step between the two heights it covers,
// stopping at the first mismatch.
package main

import "fmt"

func countMatchingSubarrays(nums, pattern []int64) int64 {
	n, m := len(nums), len(pattern)
	var count int64
	for i := 0; i < n-m; i++ {
		matches := true
		for k := 0; k < m; k++ {
			a, b := nums[i+k], nums[i+k+1]
			var fits bool
			if pattern[k] == 1 {
				fits = b > a
			} else if pattern[k] == 0 {
				fits = b == a
			} else {
				fits = b < a
			}
			if !fits {
				matches = false
				break
			}
		}
		if matches {
			count++
		}
	}
	return count
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	const count, size, rounds = 100000, 100, int64(5)
	seed := int64(3034)
	numss := make([][]int64, count)
	pats := make([][]int64, count)
	for c := 0; c < count; c++ {
		nums := make([]int64, size)
		for i := range nums {
			nums[i] = 1 + nextRandom(&seed)%3
		}
		m := 1 + nextRandom(&seed)%6
		pattern := make([]int64, m)
		for k := range pattern {
			pattern[k] = nextRandom(&seed)%3 - 1
		}
		numss[c], pats[c] = nums, pattern
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for c := 0; c < count; c++ {
			check = (check*31 + countMatchingSubarrays(numss[c], pats[c]) + round) % 1000000007
		}
	}
	fmt.Printf("%d cases of %d heights, %d rounds: checksum %d\n", count, size, rounds, check)
}
