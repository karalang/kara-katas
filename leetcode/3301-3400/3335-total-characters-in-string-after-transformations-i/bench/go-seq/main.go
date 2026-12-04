// LeetCode #3335 -- the bench in Go, the ★ arm: a count for each letter,
// moved on one transformation at a time: every letter's count goes to
// the next letter, and the `z`s become as many `a`s and as many `b`s
// besides. The length is the sum of the counts at the end.
package main

import (
	"fmt"
	"strings"
)

const mod = 1000000007

func lengthAfterTransformations(s string, t int) int64 {
	var count [26]int64
	for i := 0; i < len(s); i++ {
		count[s[i]-'a']++
	}
	for step := 0; step < t; step++ {
		var next [26]int64
		for c := 0; c < 25; c++ {
			next[c+1] = count[c]
		}
		next[0] = count[25]
		next[1] = (next[1] + count[25]) % mod
		count = next
	}
	var sum int64
	for _, c := range count {
		sum = (sum + c) % mod
	}
	return sum
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func randomWord(seed *int64, n int, low int64) string {
	letters := "abcdefghijklmnopqrstuvwxyz"
	parts := []string{}
	for i := 0; i < n; i++ {
		at := low + nextRandom(seed)%(26-low)
		parts = append(parts, letters[at:at+1])
	}
	return strings.Join(parts, "")
}

func main() {
	// 54 words of 100000 letters with 100000 transformations, the
	// constraints' most, all drawn before any is answered, each from a
	// low letter of `a` to `y` to `z`
	seed := int64(3335)
	words := []string{}
	for w := 0; w < 54; w++ {
		low := nextRandom(&seed) % 25
		words = append(words, randomWord(&seed, 100000, low))
	}
	var total, check int64
	for _, s := range words {
		length := lengthAfterTransformations(s, 100000)
		total += length
		check = (check*31 + length) % 1000000007
	}
	fmt.Printf("%d words of 100000 letters: sum %d, checksum %d\n", len(words), total, check)
}
