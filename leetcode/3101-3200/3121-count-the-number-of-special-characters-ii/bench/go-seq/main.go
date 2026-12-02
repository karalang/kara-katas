// LeetCode #3121 bench -- the ★ arm: the last lower-case and the first
// upper-case place of each letter; special when the first comes first.
package main

import (
	"fmt"
	"unicode"
)

func numberOfSpecialChars(word string) int64 {
	var lastLower, firstUpper [26]int64
	for i := 0; i < 26; i++ {
		lastLower[i], firstUpper[i] = -1, -1
	}
	i := int64(0)
	for _, c := range word {
		if unicode.IsLower(c) {
			lastLower[c-'a'] = i
		} else if firstUpper[c-'A'] == -1 {
			firstUpper[c-'A'] = i
		}
		i++
	}
	count := int64(0)
	for j := 0; j < 26; j++ {
		if lastLower[j] != -1 && firstUpper[j] != -1 && lastLower[j] < firstUpper[j] {
			count++
		}
	}
	return count
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func word(n, span, upper int64, seed *int64) []rune {
	buf := make([]rune, n)
	for i := range buf {
		letter := nextRandom(seed) % span
		base := int64(97)
		if nextRandom(seed)%1000 < upper {
			base = 65
		}
		buf[i] = rune(base + letter)
	}
	return buf
}

func main() {
	count, n := int64(20), int64(200000)
	seed := int64(3121)
	words := make([]string, count)
	for w := int64(0); w < count; w++ {
		span, stray := 26-w%20, w%4
		first := word(n/2, span, stray, &seed)
		second := word(n/2, span, 1000-stray, &seed)
		words[w] = string(append(first, second...))
	}
	check := int64(0)
	for r := 0; r < 10; r++ {
		for _, wd := range words {
			check = (check*31 + numberOfSpecialChars(wd)) % 1000000007
		}
	}
	fmt.Printf("%d words of %d letters, 10 rounds: checksum %d\n", count, n, check)
}
