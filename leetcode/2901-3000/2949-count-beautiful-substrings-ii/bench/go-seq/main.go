// LeetCode #2949: Count Beautiful Substrings II -- Go mirror of
// beauty.kara (★): each prefix counted in a map keyed by its balance and
// its vowels modulo the least `m` whose square `k` divides.
package main

import (
	"fmt"
	"strings"
)

type key struct{ balance, residue int64 }

func beautifulSubstrings(s string, k int64) int64 {
	m := int64(1)
	for m*m%k != 0 {
		m++
	}
	seen := map[key]int64{{0, 0}: 1}
	var balance, vowels, count int64
	for _, c := range s {
		if strings.ContainsRune("aeiou", c) {
			balance++
			vowels++
		} else {
			balance--
		}
		kk := key{balance, vowels % m}
		before := seen[kk]
		count += before
		seen[kk] = before + 1
	}
	return count
}

var seed int64 = 2949

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	const count, rounds = 100, 3
	alphabet := "abecidofug"
	type kase struct {
		text string
		k    int64
	}
	cases := make([]kase, 0, count)
	for c := 0; c < count; c++ {
		b := make([]byte, 50000)
		for j := range b {
			b[j] = alphabet[nextRandom()%10]
		}
		k := 1 + nextRandom()%1000
		cases = append(cases, kase{string(b), k})
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for _, c := range cases {
			check = (check*31 + beautifulSubstrings(c.text, c.k) + round) % 1000000007
		}
	}
	fmt.Printf("%d strings of 50000 letters, %d rounds: checksum %d\n", count, rounds, check)
}
