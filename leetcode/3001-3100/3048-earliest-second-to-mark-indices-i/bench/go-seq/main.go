// LeetCode #3048 -- the bench twin of mark.kara in Go.
package main

import "fmt"

func canMarkBy(nums, changeIndices []int64, s int) bool {
	last := make([]int, len(nums))
	for i := range last {
		last[i] = -1
	}
	for t := 0; t < s; t++ {
		last[changeIndices[t]-1] = t
	}
	for _, t := range last {
		if t < 0 {
			return false
		}
	}
	free := int64(0)
	for t := 0; t < s; t++ {
		i := changeIndices[t] - 1
		if last[i] == t {
			if free < nums[i] {
				return false
			}
			free -= nums[i]
		} else {
			free++
		}
	}
	return true
}

func earliestSecondToMarkIndices(nums, changeIndices []int64) int64 {
	lo, hi := 1, len(changeIndices)+1
	for lo < hi {
		mid := (lo + hi) / 2
		if canMarkBy(nums, changeIndices, mid) {
			hi = mid
		} else {
			lo = mid + 1
		}
	}
	if lo > len(changeIndices) {
		return -1
	}
	return int64(lo)
}

var seed int64 = 3048

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, n, m, rounds := 1000, int64(200), 2000, 10
	type kase struct{ nums, change []int64 }
	cases := make([]kase, 0, count)
	for c := 0; c < count; c++ {
		var k kase
		for i := int64(0); i < n; i++ {
			k.nums = append(k.nums, nextRandom()%6)
		}
		for s := 0; s < m; s++ {
			k.change = append(k.change, 1+nextRandom()%n)
		}
		cases = append(cases, k)
	}
	check := int64(0)
	for round := 0; round < rounds; round++ {
		for _, k := range cases {
			check = (check*31 + earliestSecondToMarkIndices(k.nums, k.change) + 1 + int64(round)) % 1000000007
		}
	}
	fmt.Printf("%d cases of %d indices and %d seconds, %d rounds: checksum %d\n", count, n, m, rounds, check)
}
