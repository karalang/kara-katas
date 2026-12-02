// LeetCode #1967 bench: 100 words of 100 letters from `ab` drawn once, each
// with 100 patterns, 50 pieces of the word and 50 random strings of up to
// 100 letters; then 20000 calls of the ★ arm, each on the word and patterns
// the checksum so far picks.

package main

import (
	"fmt"
	"strings"
)

func numOfStrings(patterns []string, word string) int64 {
	// each pattern tested with `strings.Contains`, the patterns that pass
	// counted
	var count int64
	for _, p := range patterns {
		if strings.Contains(word, p) {
			count++
		}
	}
	return count
}

var seed int64 = 1967

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func randomWord(n int64) string {
	w := make([]byte, n)
	for i := range w {
		w[i] = byte('a' + nextRandom()%2)
	}
	return string(w)
}

func main() {
	words := make([]string, 0, 100)
	sets := make([][]string, 0, 100)
	for s := 0; s < 100; s++ {
		word := randomWord(100)
		patterns := make([]string, 0, 100)
		for p := 0; p < 50; p++ {
			i := nextRandom() % 100
			j := i + 1 + nextRandom()%(100-i)
			patterns = append(patterns, word[i:j])
		}
		for p := 0; p < 50; p++ {
			n := 1 + nextRandom()%100
			patterns = append(patterns, randomWord(n))
		}
		words = append(words, word)
		sets = append(sets, patterns)
	}
	var check int64
	for r := 0; r < 20000; r++ {
		k := check % 100
		check = (check*31 + numOfStrings(sets[k], words[k])) % 1000000007
	}
	fmt.Printf("20000 calls: checksum %d\n", check)
}
