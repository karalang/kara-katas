// LeetCode #3106 bench -- the ★ arm's mirror: greedy from the left, each
// letter to 'a' when the budget covers its cyclic distance, else pulled
// down by the whole budget.
package main

import "fmt"

func getSmallestString(s []byte, k int64) []byte {
	left := k
	out := make([]byte, 0, len(s))
	for _, b := range s {
		up := int64(b - 'a')
		toA := min(up, 26-up)
		if toA <= left {
			left -= toA
			out = append(out, 'a')
		} else {
			out = append(out, b-byte(left))
			left = 0
		}
	}
	return out
}

func digest(t []byte) int64 {
	h := int64(0)
	for _, b := range t {
		h = (h*131 + int64(b)) % 1000000007
	}
	return h
}

var seed int64 = 3106

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, size := 12, 400000
	cases := make([][]byte, 0, count)
	for c := 0; c < count; c++ {
		s := make([]byte, size)
		for j := range s {
			s[j] = byte('a' + nextRandom()%26)
		}
		cases = append(cases, s)
	}
	check := int64(0)
	for r, s := range cases {
		// five budgets, 260000 apart, from 20000 r
		for j := 0; j < 5; j++ {
			k := 20000*int64(r) + 260000*int64(j)
			check = (check*31 + digest(getSmallestString(s, k))) % 1000000007
		}
	}
	fmt.Printf("%d strings of %d letters, 5 budgets each: checksum %d\n", count, size, check)
}
