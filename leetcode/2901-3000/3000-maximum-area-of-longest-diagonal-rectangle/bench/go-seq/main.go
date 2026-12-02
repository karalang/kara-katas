// LeetCode #3000: Maximum Area of Longest Diagonal Rectangle -- the
// bench twin of diagonal.kara: the diagonals compared squared, the area
// breaking a tie, in one pass.
package main

import "fmt"

func areaOfMaxDiagonal(dimensions [][]int64) int64 {
	bestDiagonal, bestArea := int64(0), int64(0)
	for _, d := range dimensions {
		diagonal := d[0]*d[0] + d[1]*d[1]
		area := d[0] * d[1]
		if diagonal > bestDiagonal || (diagonal == bestDiagonal && area > bestArea) {
			bestDiagonal = diagonal
			bestArea = area
		}
	}
	return bestArea
}

var seed int64 = 3000

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, rounds := 20000, int64(50)
	cases := make([][][]int64, 0, count)
	for c := 0; c < count; c++ {
		dimensions := make([][]int64, 100)
		for i := range dimensions {
			a := 1 + nextRandom()%100
			b := 1 + nextRandom()%100
			dimensions[i] = []int64{a, b}
		}
		cases = append(cases, dimensions)
	}
	check := int64(0)
	for round := int64(0); round < rounds; round++ {
		for _, dimensions := range cases {
			check = (check*31 + areaOfMaxDiagonal(dimensions) + round) % 1000000007
		}
	}
	fmt.Printf("%d lists of 100 rectangles, %d rounds: checksum %d\n", count, rounds, check)
}
