// LeetCode #2967: Minimum Cost to Make Array Equalindromic -- Go mirror
// of equal.kara (★): the nearest palindromes at or below and at or above
// the median, found by stepping and reversing the digits.
package main

import (
	"fmt"
	"sort"
)

func reversed(x int64) int64 {
	var back int64
	for rest := x; rest > 0; rest /= 10 {
		back = back*10 + rest%10
	}
	return back
}

func cost(nums []int64, y int64) int64 {
	var total int64
	for _, x := range nums {
		if x > y {
			total += x - y
		} else {
			total += y - x
		}
	}
	return total
}

func minimumCost(nums []int64) int64 {
	sorted := append([]int64(nil), nums...)
	sort.Slice(sorted, func(a, b int) bool { return sorted[a] < sorted[b] })
	median := sorted[len(sorted)/2]
	low, high := median, median
	for reversed(low) != low {
		low--
	}
	for reversed(high) != high {
		high++
	}
	return min(cost(sorted, low), cost(sorted, high))
}

var seed int64 = 2967

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	const count, rounds = 1000, 3
	cases := make([][]int64, count)
	for c := range cases {
		cases[c] = make([]int64, 1000)
		for i := range cases[c] {
			hi := nextRandom()
			cases[c][i] = 1 + (hi*32768+nextRandom())%1000000000
		}
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for _, nums := range cases {
			check = (check*31 + minimumCost(nums) + round) % 1000000007
		}
	}
	fmt.Printf("%d arrays of 1000 numbers, %d rounds: checksum %d\n", count, rounds, check)
}
