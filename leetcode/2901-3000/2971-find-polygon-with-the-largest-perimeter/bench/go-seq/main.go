// LeetCode #2971: Find Polygon With the Largest Perimeter -- Go mirror
// of polygon.kara (★): sorted rising, the numbers before each one
// summed; the last side they add up to more than gives the largest
// perimeter.
package main

import (
	"fmt"
	"sort"
)

func largestPerimeter(nums []int64) int64 {
	sorted := append([]int64(nil), nums...)
	sort.Slice(sorted, func(a, b int) bool { return sorted[a] < sorted[b] })
	var before int64
	best := int64(-1)
	for _, x := range sorted {
		if before > x {
			best = before + x
		}
		before += x
	}
	return best
}

var seed int64 = 2971

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	const count, rounds = 2000, 5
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
			check = (check*31 + largestPerimeter(nums)%1000000007 + round) % 1000000007
		}
	}
	fmt.Printf("%d lists of 1000 numbers, %d rounds: checksum %d\n", count, rounds, check)
}
