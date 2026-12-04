// LeetCode #3330 -- the bench in Go, the ★ arm: the word itself, and one
// more possible original for each letter equal to the one before it.
// Every 100-letter word of a text of 1000000 letters, each copied out
// with strings.Clone as the ★ arm's `substring` does.
package main

import (
	"fmt"
	"strings"
)

func possibleStringCount(word string) int64 {
	var count int64 = 1
	for i := 1; i < len(word); i++ {
		if word[i] == word[i-1] {
			count++
		}
	}
	return count
}

var seed int64 = 3330

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func randomWord(n int, top int64) string {
	letters := "abcdefghijklmnopqrstuvwxyz"
	var b strings.Builder
	for i := 0; i < n; i++ {
		at := nextRandom() % top
		b.WriteString(letters[at : at+1])
	}
	return b.String()
}

func main() {
	// a text of 1000000 letters from the first 3, drawn at random, and
	// every word of 100 letters in it, the constraints' most, each copied
	// out and counted
	text := randomWord(1000000, 3)
	var words, total, check int64
	for i := 0; i+100 <= len(text); i++ {
		count := possibleStringCount(strings.Clone(text[i : i+100]))
		words++
		total += count
		check = (check*31 + count) % 1000000007
	}
	fmt.Printf("%d words of 100 letters: sum %d, checksum %d\n", words, total, check)
}
