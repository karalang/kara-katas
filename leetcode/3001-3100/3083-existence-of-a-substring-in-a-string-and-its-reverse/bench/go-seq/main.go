// LeetCode #3083 bench -- the ★ arm: the two-letter pieces in a set,
// and true when any piece's mirror is there too.
package main

import "fmt"

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func isSubstringPresent(s []byte) bool {
	pieces := make(map[[2]byte]struct{})
	for i := 1; i < len(s); i++ {
		pieces[[2]byte{s[i-1], s[i]}] = struct{}{}
	}
	for p := range pieces {
		if _, ok := pieces[[2]byte{p[1], p[0]}]; ok {
			return true
		}
	}
	return false
}

func main() {
	count, size, rounds := 100, 100000, 2
	letters := "abcdefghijklmnopqrstuvwxyz"
	seed := int64(3083)
	cases := make([][]byte, count)
	for c := 0; c < count; c++ {
		s := make([]byte, size)
		for i := range s {
			if c%2 == 0 {
				s[i] = letters[i%26]
			} else {
				s[i] = letters[nextRandom(&seed)%26]
			}
		}
		cases[c] = s
	}
	var check int64
	for round := 0; round < rounds; round++ {
		for _, s := range cases {
			present := int64(0)
			if isSubstringPresent(s) {
				present = 1
			}
			check = (check*31 + present + 1 + int64(round)) % 1000000007
		}
	}
	fmt.Printf("%d strings of %d letters, %d rounds: checksum %d\n", count, size, rounds, check)
}
