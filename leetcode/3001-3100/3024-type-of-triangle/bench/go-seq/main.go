// LeetCode #3024: Type of Triangle -- the bench twin of triangle.kara:
// the sides sorted, no triangle when the two shorter ones reach no
// further than the longest, then the kind read off the sorted sides.
// Go's strings are immutable, so the kind comes back without a copy.
package main

import (
	"fmt"
	"sort"
)

func triangleType(nums []int64) string {
	sides := append([]int64(nil), nums...)
	sort.Slice(sides, func(i, j int) bool { return sides[i] < sides[j] })
	if sides[0]+sides[1] <= sides[2] {
		return "none"
	}
	if sides[0] == sides[2] {
		return "equilateral"
	} else if sides[0] == sides[1] || sides[1] == sides[2] {
		return "isosceles"
	}
	return "scalene"
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	const count, rounds = 200000, int64(10)
	tops := []int64{3, 10, 100}
	seed := int64(3024)
	cases := make([][]int64, count)
	for c := range cases {
		top := tops[nextRandom(&seed)%3]
		cases[c] = make([]int64, 3)
		for i := range cases[c] {
			cases[c][i] = 1 + nextRandom(&seed)%top
		}
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for _, nums := range cases {
			check = (check*31 + int64(len(triangleType(nums))) + round) % 1000000007
		}
	}
	fmt.Printf("%d triples, %d rounds: checksum %d\n", count, rounds, check)
}
