// LeetCode #2975: Maximum Square Area by Removing Fences From a Field --
// the bench twin of squares.kara: every horizontal gap in a set, every
// vertical gap looked up in it, the largest found squared.
package main

import (
	"fmt"
	"slices"
)

func abs(x int64) int64 {
	if x < 0 {
		return -x
	}
	return x
}

func maximizeSquareArea(m, n int64, hFences, vFences []int64) int64 {
	hs := append(slices.Clone(hFences), 1, m)
	vs := append(slices.Clone(vFences), 1, n)
	gaps := map[int64]struct{}{}
	for i := 0; i < len(hs); i++ {
		for j := i + 1; j < len(hs); j++ {
			gaps[abs(hs[i]-hs[j])] = struct{}{}
		}
	}
	side := int64(0)
	for i := 0; i < len(vs); i++ {
		for j := i + 1; j < len(vs); j++ {
			gap := abs(vs[i] - vs[j])
			if gap > side {
				if _, ok := gaps[gap]; ok {
					side = gap
				}
			}
		}
	}
	if side == 0 {
		return -1
	}
	return side * side % 1000000007
}

var seed int64 = 2975

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func fences(k, side int64) []int64 {
	places := []int64{}
	if side > 2 {
		for i := int64(0); i < k; i++ {
			wide := nextRandom()*32768 + nextRandom()
			places = append(places, 2+wide%(side-2))
		}
	}
	slices.Sort(places)
	places = slices.Compact(places)
	for i := len(places) - 1; i >= 1; i-- {
		j := nextRandom() % int64(i+1)
		places[i], places[j] = places[j], places[i]
	}
	return places
}

func main() {
	count, rounds := 50, int64(3)
	m, n := int64(1000000000), int64(999999999)
	type field struct{ h, v []int64 }
	cases := []field{}
	for c := 0; c < count; c++ {
		h := fences(600, m)
		v := fences(600, n)
		cases = append(cases, field{h, v})
	}
	check := int64(0)
	for round := int64(0); round < rounds; round++ {
		for _, f := range cases {
			check = (check*31 + maximizeSquareArea(m, n, f.h, f.v) + round) % 1000000007
		}
	}
	fmt.Printf("%d fields with 600 fences each way, %d rounds: checksum %d\n", count, rounds, check)
}
