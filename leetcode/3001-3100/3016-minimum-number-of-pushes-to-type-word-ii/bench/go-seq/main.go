// LeetCode #3016: Minimum Number of Pushes to Type Word II -- the bench
// twin of pushes.kara: each letter's count, sorted largest first, the
// i-th costing i / 8 + 1 pushes a time.
package main

import (
	"fmt"
	"sort"
)

func minimumPushes(word string) int64 {
	counts := make([]int64, 26)
	for i := 0; i < len(word); i++ {
		counts[word[i]-'a']++
	}
	sort.Slice(counts, func(a, b int) bool { return counts[a] > counts[b] })
	var total int64
	for i, c := range counts {
		total += (int64(i)/8 + 1) * c
	}
	return total
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	const count, n, rounds = 100, 100000, int64(3)
	alphabet := "abcdefghijklmnopqrstuvwxyz"
	seed := int64(3016)
	words := make([]string, 0, count)
	for c := 0; c < count; c++ {
		b := make([]byte, n)
		for i := 0; i < n; i++ {
			x := nextRandom(&seed) % 26
			y := nextRandom(&seed) % 26
			b[i] = alphabet[min(x, y)]
		}
		words = append(words, string(b))
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for _, word := range words {
			check = (check*31 + minimumPushes(word) + round) % 1000000007
		}
	}
	fmt.Printf("%d words of %d letters, %d rounds: checksum %d\n", count, n, rounds, check)
}
