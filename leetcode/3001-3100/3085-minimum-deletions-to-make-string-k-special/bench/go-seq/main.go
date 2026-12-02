// LeetCode #3085 bench -- the ★ arm's mirror: each present count tried as
// the floor; fewer copies go whole, more than floor + k are cut to it.
package main

import "fmt"

func minimumDeletions(word []byte, k int64) int64 {
	var counts [26]int64
	for _, b := range word {
		counts[b-'a']++
	}
	best := int64(len(word))
	for _, floor := range counts {
		if floor == 0 {
			continue
		}
		var deleted int64
		for _, f := range counts {
			if f < floor {
				deleted += f
			} else if f > floor+k {
				deleted += f - floor - k
			}
		}
		if deleted < best {
			best = deleted
		}
	}
	return best
}

var seed int64 = 3085

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, size, rounds := 8, 500000, 12
	letters := []byte("abcdefghijklmnopqrstuvwxyz")
	cases := make([][]byte, count)
	for c := range cases {
		s := make([]byte, size)
		for j := range s {
			a := nextRandom() % 26
			b := nextRandom() % 26
			if b < a {
				a = b
			}
			s[j] = letters[a]
		}
		cases[c] = s
	}
	var check int64
	for round := 0; round < rounds; round++ {
		for i, s := range cases {
			k := int64((i*1000 + round*7919) % 50000)
			check = (check*31 + minimumDeletions(s, k)) % 1000000007
		}
	}
	fmt.Printf("%d strings of %d letters, %d rounds: checksum %d\n", count, size, rounds, check)
}
