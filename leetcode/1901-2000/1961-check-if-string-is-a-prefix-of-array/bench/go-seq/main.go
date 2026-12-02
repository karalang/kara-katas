// LeetCode #1961 bench: 100 lists of 100 random words of 1 to 20 letters
// built once, each with five strings to try, the first 10, 30 and 50 words
// joined, the 50 joined less a letter, and a random 500 letters; then
// 10^6 calls of the ★ arm, each on the list and string the checksum so far
// picks.

package main

import (
	"fmt"
	"strings"
)

// the words joined one at a time, `s` compared once the joined text is as
// long as it
func isPrefixString(s string, words []string) bool {
	var joined strings.Builder
	for _, w := range words {
		joined.WriteString(w)
		if joined.Len() >= len(s) {
			return joined.String() == s
		}
	}
	return false
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func randomWord(seed *int64, n int64) string {
	b := make([]byte, n)
	for i := range b {
		b[i] = byte('a' + nextRandom(seed)%26)
	}
	return string(b)
}

func main() {
	seed := int64(1961)
	lists := make([][]string, 0, 100)
	queries := make([][]string, 0, 100)
	for t := 0; t < 100; t++ {
		words := make([]string, 0, 100)
		for i := 0; i < 100; i++ {
			l := 1 + nextRandom(&seed)%20
			words = append(words, randomWord(&seed, l))
		}
		fifty := strings.Join(words[:50], "")
		q := []string{strings.Join(words[:10], ""), strings.Join(words[:30], ""), fifty, fifty[:len(fifty)-1], randomWord(&seed, 500)}
		lists = append(lists, words)
		queries = append(queries, q)
	}
	check := int64(0)
	for c := 0; c < 1000000; c++ {
		i := check % 100
		add := int64(3)
		if isPrefixString(queries[i][check%5], lists[i]) {
			add = 7
		}
		check = (check*31 + add) % 1000000007
	}
	fmt.Printf("1000000 calls: checksum %d\n", check)
}
