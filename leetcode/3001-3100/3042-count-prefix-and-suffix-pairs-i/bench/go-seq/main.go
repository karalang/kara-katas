// LeetCode #3042: Count Prefix and Suffix Pairs I -- the bench twin of
// pairs.kara: every pair i < j tried, counted when words[i] both starts
// and ends words[j].
package main

import (
	"fmt"
	"strings"
)

func countPrefixSuffixPairs(words []string) int64 {
	var count int64
	for j := range words {
		for i := 0; i < j; i++ {
			if strings.HasPrefix(words[j], words[i]) && strings.HasSuffix(words[j], words[i]) {
				count++
			}
		}
	}
	return count
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	const count, size, rounds = 4000, 50, int64(25)
	seed := int64(3042)
	cases := make([][]string, count)
	for c := range cases {
		words := make([]string, size)
		for i := range words {
			length := 1 + nextRandom(&seed)%10
			b := make([]byte, length)
			for k := range b {
				if nextRandom(&seed)%4 == 0 {
					b[k] = 'b'
				} else {
					b[k] = 'a'
				}
			}
			words[i] = string(b)
		}
		cases[c] = words
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for _, words := range cases {
			check = (check*31 + countPrefixSuffixPairs(words) + round) % 1000000007
		}
	}
	fmt.Printf("%d lists of %d words, %d rounds: checksum %d\n", count, size, rounds, check)
}
