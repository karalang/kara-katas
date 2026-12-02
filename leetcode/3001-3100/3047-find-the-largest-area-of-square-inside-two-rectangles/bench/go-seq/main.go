// LeetCode #3047 -- the bench twin of square.kara in Go.
package main

import "fmt"

func largestSquareArea(bottomLeft, topRight [][]int64) int64 {
	n := len(bottomLeft)
	side := int64(0)
	for i := 0; i < n; i++ {
		for j := i + 1; j < n; j++ {
			width := min(topRight[i][0], topRight[j][0]) - max(bottomLeft[i][0], bottomLeft[j][0])
			height := min(topRight[i][1], topRight[j][1]) - max(bottomLeft[i][1], bottomLeft[j][1])
			side = max(side, min(width, height))
		}
	}
	return side * side
}

var seed int64 = 3047

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, size, rounds := 10, 1000, 3
	type set struct{ bl, tr [][]int64 }
	cases := make([]set, 0, count)
	for c := 0; c < count; c++ {
		var s set
		for i := 0; i < size; i++ {
			a := 1 + nextRandom()%5000
			b := 1 + nextRandom()%5000
			cc := a + 1 + nextRandom()%5000
			d := b + 1 + nextRandom()%5000
			s.bl = append(s.bl, []int64{a, b})
			s.tr = append(s.tr, []int64{cc, d})
		}
		cases = append(cases, s)
	}
	check := int64(0)
	for round := 0; round < rounds; round++ {
		for _, s := range cases {
			check = (check*31 + largestSquareArea(s.bl, s.tr)%1000000007 + int64(round)) % 1000000007
		}
	}
	fmt.Printf("%d sets of %d rectangles, %d rounds: checksum %d\n", count, size, rounds, check)
}
