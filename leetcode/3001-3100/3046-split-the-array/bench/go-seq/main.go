// LeetCode #3046 -- the bench twin of split.kara in Go.
package main

import "fmt"

func isPossibleToSplit(nums []int64) bool {
	counts := make(map[int64]int64)
	for _, x := range nums {
		counts[x]++
	}
	for _, c := range counts {
		if c > 2 {
			return false
		}
	}
	return true
}

var seed int64 = 3046

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, size, rounds := 20000, 100, 10
	cases := make([][]int64, count)
	for c := range cases {
		cases[c] = make([]int64, size)
		for i := range cases[c] {
			cases[c][i] = 1 + nextRandom()%100
		}
	}
	check := int64(0)
	for round := 0; round < rounds; round++ {
		for _, nums := range cases {
			split := int64(1)
			if isPossibleToSplit(nums) {
				split = 2
			}
			check = (check*31 + split + int64(round)) % 1000000007
		}
	}
	fmt.Printf("%d arrays of %d numbers, %d rounds: checksum %d\n", count, size, rounds, check)
}
