// LeetCode #3120 bench -- the ★ arm: two tables of 26 flags, one per
// case; a letter is special when both of its flags are up.
package main

import (
	"fmt"
	"unicode"
)

func numberOfSpecialChars(word string) int64 {
	var lower, upper [26]bool
	for _, c := range word {
		if unicode.IsLower(c) {
			lower[c-'a'] = true
		} else {
			upper[c-'A'] = true
		}
	}
	count := int64(0)
	for i := 0; i < 26; i++ {
		if lower[i] && upper[i] {
			count++
		}
	}
	return count
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	count, n := int64(20), int64(200000)
	seed := int64(3120)
	words := make([]string, count)
	for w := int64(0); w < count; w++ {
		span, upper := 26-w%26, w%11
		buf := make([]rune, n)
		for i := range buf {
			letter := nextRandom(&seed) % span
			base := int64(97)
			if nextRandom(&seed)%10 < upper {
				base = 65
			}
			buf[i] = rune(base + letter)
		}
		words[w] = string(buf)
	}
	check := int64(0)
	for r := 0; r < 5; r++ {
		for _, word := range words {
			check = (check*31 + numberOfSpecialChars(word)) % 1000000007
		}
	}
	fmt.Printf("%d words of %d letters, 5 rounds: checksum %d\n", count, n, check)
}
