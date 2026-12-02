// LeetCode #3002: Maximum Size of a Set After Removals -- the bench twin
// of removals.kara: each side keeps as many of its own values as fit,
// the values both hold fill the rest, and the set never passes n.
package main

import "fmt"

func maximumSetSize(nums1, nums2 []int64) int64 {
	n := int64(len(nums1))
	s1 := map[int64]struct{}{}
	for _, x := range nums1 {
		s1[x] = struct{}{}
	}
	s2 := map[int64]struct{}{}
	for _, x := range nums2 {
		s2[x] = struct{}{}
	}
	common := int64(0)
	for x := range s1 {
		if _, ok := s2[x]; ok {
			common++
		}
	}
	only1 := min(int64(len(s1))-common, n/2)
	only2 := min(int64(len(s2))-common, n/2)
	return min(only1+only2+common, n)
}

var seed int64 = 3002

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, rounds := 50, int64(50)
	type pair struct{ a, b []int64 }
	cases := make([]pair, 0, count)
	for c := 0; c < count; c++ {
		top := int64(1000000000)
		if c%2 == 0 {
			top = 10000
		}
		a := make([]int64, 20000)
		for i := range a {
			hi := nextRandom()
			a[i] = 1 + (hi*32768+nextRandom())%top
		}
		b := make([]int64, 20000)
		for i := range b {
			hi := nextRandom()
			b[i] = 1 + (hi*32768+nextRandom())%top
		}
		cases = append(cases, pair{a, b})
	}
	check := int64(0)
	for round := int64(0); round < rounds; round++ {
		for _, p := range cases {
			check = (check*31 + maximumSetSize(p.a, p.b) + round) % 1000000007
		}
	}
	fmt.Printf("%d pairs of 20000 numbers, %d rounds: checksum %d\n", count, rounds, check)
}
