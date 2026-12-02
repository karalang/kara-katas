// LeetCode #2974: Minimum Number Game -- the bench twin of game.kara: the
// numbers sorted with each pair swapped.
package main

import (
	"fmt"
	"slices"
)

func numberGame(nums []int64) []int64 {
	arr := slices.Clone(nums)
	slices.Sort(arr)
	for i := 0; i < len(arr); i += 2 {
		arr[i], arr[i+1] = arr[i+1], arr[i]
	}
	return arr
}

var seed int64 = 2974

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, rounds := 100000, int64(10)
	cases := make([][]int64, count)
	for c := range cases {
		cases[c] = make([]int64, 100)
		for i := range cases[c] {
			cases[c][i] = 1 + nextRandom()%100
		}
	}
	check := int64(0)
	for round := int64(0); round < rounds; round++ {
		for _, nums := range cases {
			arr := numberGame(nums)
			check = (check*31 + arr[0]*101 + arr[99] + round) % 1000000007
		}
	}
	fmt.Printf("%d lists of 100 numbers, %d rounds: checksum %d\n", count, rounds, check)
}
