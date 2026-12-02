// LeetCode #3031: Minimum Time to Revert Word to Initial State II -- the
// bench twin of time.kara: the prefix function, every border marked by
// following it down, and the first t whose rest after t * k letters is a
// border, or which leaves nothing.
package main

import (
	"fmt"
	"strings"
)

func minimumTimeToInitialState(word string, k int) int64 {
	s := []rune(word)
	n := len(s)
	pi := make([]int, n)
	for i := 1; i < n; i++ {
		j := pi[i-1]
		for j > 0 && s[i] != s[j] {
			j = pi[j-1]
		}
		if s[i] == s[j] {
			j++
		}
		pi[i] = j
	}
	border := make([]bool, n+1)
	for b := pi[n-1]; b > 0; b = pi[b-1] {
		border[b] = true
	}
	t := 1
	for t*k < n && !border[n-t*k] {
		t++
	}
	return int64(t)
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	const count, n, rounds = 10, 1000000, int64(3)
	seed := int64(3031)
	words := make([]string, count)
	ks := make([]int, count)
	for c := 0; c < count; c++ {
		var b strings.Builder
		for i := 0; i < n; i++ {
			if nextRandom(&seed)%8 == 0 {
				b.WriteByte('b')
			} else {
				b.WriteByte('a')
			}
		}
		words[c] = b.String()
		ks[c] = int(1 + nextRandom(&seed)%10)
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for c := 0; c < count; c++ {
			check = (check*31 + minimumTimeToInitialState(words[c], ks[c]) + round) % 1000000007
		}
	}
	fmt.Printf("%d words of %d letters, %d rounds: checksum %d\n", count, n, rounds, check)
}
