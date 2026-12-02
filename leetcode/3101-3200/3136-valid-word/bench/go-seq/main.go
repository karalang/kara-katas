// LeetCode #3136 -- the ★ arm in Go: one pass with two flags; any
// character that is neither a letter nor a digit ends it at once.
package main

import (
	"fmt"
	"strings"
)

func isValid(word string) bool {
	if len(word) < 3 {
		return false
	}
	vowel, consonant := false, false
	for _, c := range word {
		if (c >= 'a' && c <= 'z') || (c >= 'A' && c <= 'Z') {
			if strings.ContainsRune("aeiouAEIOU", c) {
				vowel = true
			} else {
				consonant = true
			}
		} else if !(c >= '0' && c <= '9') {
			return false
		}
	}
	return vowel && consonant
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	pools := []string{"aeiouAEIOUbcdxyzBCDXYZ", "aEbC0123456789", "aeIOUbcdXYZ0189@#$"}
	seed := int64(3136)
	words := make([]string, 0, 100000)
	for w := 0; w < 100000; w++ {
		pool := pools[nextRandom(&seed)%3]
		n := 1 + nextRandom(&seed)%20
		out := make([]byte, n)
		for i := range out {
			out[i] = pool[nextRandom(&seed)%int64(len(pool))]
		}
		words = append(words, string(out))
	}
	check := int64(0)
	for r := 0; r < 50; r++ {
		for place, word := range words {
			if isValid(word) {
				check = (check*31 + int64(place)) % 1000000007
			}
		}
	}
	fmt.Printf("100000 words, 50 rounds: checksum %d\n", check)
}
