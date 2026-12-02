// LeetCode #3137 -- the ★ arm in Go: n / k blocks less the count of the
// most frequent block, the blocks tallied in a map keyed by the block's
// text.
package main

import (
	"fmt"
	"strings"
)

func minimumOperationsToMakeKPeriodic(word string, k int) int64 {
	blocks := len(word) / k
	counts := map[string]int64{}
	for b := 0; b < blocks; b++ {
		counts[word[b*k:(b+1)*k]]++
	}
	best := int64(0)
	for _, c := range counts {
		if c > best {
			best = c
		}
	}
	return int64(blocks) - best
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func word(blocks, k int, kinds, letters int64, seed *int64) string {
	pool := make([]string, kinds)
	for p := range pool {
		b := make([]byte, k)
		for i := range b {
			b[i] = byte(97 + nextRandom(seed)%letters)
		}
		pool[p] = string(b)
	}
	var out strings.Builder
	for i := 0; i < blocks; i++ {
		out.WriteString(pool[nextRandom(seed)%kinds])
	}
	return out.String()
}

func main() {
	ks := []int{1, 2, 4, 5, 8, 10, 16, 20, 25, 40, 50, 100}
	seed := int64(3137)
	words := make([]string, len(ks))
	for i, k := range ks {
		words[i] = word(100000/k, k, 20, 3, &seed)
	}
	check := int64(0)
	for r := 0; r < 120; r++ {
		for i, w := range words {
			check = (check*31 + minimumOperationsToMakeKPeriodic(w, ks[i])) % 1000000007
		}
	}
	fmt.Printf("12 words of 100000 letters, 120 rounds: checksum %d\n", check)
}
