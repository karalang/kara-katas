// LeetCode #3019: Number of Changing Keys -- the bench twin of
// keys.kara: the string lowered once, and every pair of neighbours that
// differ counted.
package main

import (
	"fmt"
	"strings"
)

func countKeyChanges(s string) int64 {
	low := strings.ToLower(s)
	var changes int64
	for i := 1; i < len(low); i++ {
		if low[i] != low[i-1] {
			changes++
		}
	}
	return changes
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	const count, n, rounds = 100000, 100, int64(10)
	letters := "abcABC"
	seed := int64(3019)
	strs := make([]string, 0, count)
	for c := 0; c < count; c++ {
		b := make([]byte, n)
		for i := range b {
			b[i] = letters[nextRandom(&seed)%6]
		}
		strs = append(strs, string(b))
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for _, s := range strs {
			check = (check*31 + countKeyChanges(s) + round) % 1000000007
		}
	}
	fmt.Printf("%d strings of %d letters, %d rounds: checksum %d\n", count, n, rounds, check)
}
