// LeetCode #3081 bench -- the ★ arm: each question mark takes the
// letter used least so far, the smallest on a tie; the chosen letters
// are sorted and written into the marks left to right.
package main

import (
	"fmt"
	"sort"
)

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func minimizeStringValue(s []byte) []byte {
	var count [26]int64
	for _, c := range s {
		if c != '?' {
			count[c-'a']++
		}
	}
	chosen := make([]byte, 0)
	for _, c := range s {
		if c == '?' {
			best := 0
			for l := 1; l < 26; l++ {
				if count[l] < count[best] {
					best = l
				}
			}
			count[best]++
			chosen = append(chosen, byte('a'+best))
		}
	}
	sort.Slice(chosen, func(i, j int) bool { return chosen[i] < chosen[j] })
	out := make([]byte, len(s))
	next := 0
	for i, c := range s {
		if c == '?' {
			out[i] = chosen[next]
			next++
		} else {
			out[i] = c
		}
	}
	return out
}

func main() {
	count, size, rounds := 20, 100000, 4
	letters := "abcdefghijklmnopqrstuvwxyz"
	seed := int64(3081)
	cases := make([][]byte, count)
	for c := 0; c < count; c++ {
		s := make([]byte, size)
		for i := range s {
			if nextRandom(&seed)%2 == 0 {
				s[i] = '?'
			} else {
				s[i] = letters[nextRandom(&seed)%26]
			}
		}
		cases[c] = s
	}
	var check int64
	for round := 0; round < rounds; round++ {
		for _, s := range cases {
			for _, b := range minimizeStringValue(s) {
				check = (check*131 + int64(b)) % 1000000007
			}
			check = (check*131 + 1 + int64(round)) % 1000000007
		}
	}
	fmt.Printf("%d strings of %d letters, %d rounds: checksum %d\n", count, size, rounds, check)
}
