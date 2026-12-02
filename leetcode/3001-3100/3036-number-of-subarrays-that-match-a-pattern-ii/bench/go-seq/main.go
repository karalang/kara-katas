// LeetCode #3036: Number of Subarrays That Match a Pattern II -- the
// bench twin of matching.kara: Knuth-Morris-Pratt over the signs of the
// steps, the pattern's failure table built once, the matched length
// falling back through it on a mismatch.
package main

import "fmt"

func sign(x int64) int64 {
	if x > 0 {
		return 1
	}
	if x < 0 {
		return -1
	}
	return 0
}

func countMatchingSubarrays(nums, pattern []int64) int64 {
	m := len(pattern)
	fail := make([]int, m)
	k := 0
	for i := 1; i < m; i++ {
		for k > 0 && pattern[i] != pattern[k] {
			k = fail[k-1]
		}
		if pattern[i] == pattern[k] {
			k++
		}
		fail[i] = k
	}
	var count int64
	k = 0
	for i := 1; i < len(nums); i++ {
		s := sign(nums[i] - nums[i-1])
		for k > 0 && (k == m || s != pattern[k]) {
			k = fail[k-1]
		}
		if s == pattern[k] {
			k++
		}
		if k == m {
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
	const count, size, rounds = 10, 1000000, int64(10)
	seed := int64(3036)
	numss := make([][]int64, count)
	pats := make([][]int64, count)
	for c := 0; c < count; c++ {
		nums := make([]int64, size)
		for i := range nums {
			nums[i] = 1 + nextRandom(&seed)%3
		}
		m := 3 + nextRandom(&seed)%8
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
