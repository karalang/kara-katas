// LeetCode #2942 bench -- mirror of words.kara: each word asked whether
// it contains the letter.
package main

import (
	"fmt"
	"strings"
)

func findWordsContaining(words []string, x rune) []int64 {
	var found []int64
	for i, word := range words {
		if strings.ContainsRune(word, x) {
			found = append(found, int64(i))
		}
	}
	return found
}

var seed int64 = 2942

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, rounds := 4000, 50
	type kase struct {
		words []string
		x     rune
	}
	cases := make([]kase, 0, count)
	for c := 0; c < count; c++ {
		words := make([]string, 50)
		for w := range words {
			b := make([]byte, 50)
			for j := range b {
				b[j] = byte('a' + nextRandom()%26)
			}
			words[w] = string(b)
		}
		x := rune('a' + nextRandom()%26)
		cases = append(cases, kase{words, x})
	}
	var check int64
	for round := 0; round < rounds; round++ {
		for _, k := range cases {
			check = (check*31 + int64(len(findWordsContaining(k.words, k.x))) + int64(round)) % 1000000007
		}
	}
	fmt.Printf("%d cases of 50 words, %d rounds: checksum %d\n", count, rounds, check)
}
