// LeetCode #3029: Minimum Time to Revert Word to Initial State I -- the
// bench twin of revert.kara: the first t whose rest after t * k letters
// is the word's own start, or which leaves nothing.
package main

import (
	"fmt"
	"slices"
	"strings"
)

func minimumTimeToInitialState(word string, k int) int64 {
	letters := []rune(word)
	n := len(letters)
	t := 1
	for t*k < n && !slices.Equal(letters[t*k:], letters[:n-t*k]) {
		t++
	}
	return int64(t)
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	const count, n, rounds = 200000, 50, int64(10)
	seed := int64(3029)
	words := make([]string, count)
	ks := make([]int, count)
	for c := 0; c < count; c++ {
		var b strings.Builder
		for i := 0; i < n; i++ {
			b.WriteByte("ab"[nextRandom(&seed)%2])
		}
		words[c] = b.String()
		ks[c] = int(1 + nextRandom(&seed)%5)
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for c := 0; c < count; c++ {
			check = (check*31 + minimumTimeToInitialState(words[c], ks[c]) + round) % 1000000007
		}
	}
	fmt.Printf("%d words of %d letters, %d rounds: checksum %d\n", count, n, rounds, check)
}
