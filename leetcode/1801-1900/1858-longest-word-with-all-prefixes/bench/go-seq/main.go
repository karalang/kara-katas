// LeetCode #1858 bench -- Go: the star arm (map of words, prefix
// slices looked up) on 200 rounds of 20000 prefix-chain words: 2000
// length-10 bases over a..z drawn from the LCG, all prefixes emitted.
package main

import "fmt"

func longestWord(words []string) string {
	seen := make(map[string]bool, len(words))
	for _, w := range words {
		seen[w] = true
	}
	best := ""
	for _, w := range words {
		ok := true
		for i := 1; i <= len(w); i++ {
			if !seen[w[:i]] {
				ok = false
				break
			}
		}
		if ok && (len(w) > len(best) || (len(w) == len(best) && w < best)) {
			best = w
		}
	}
	return best
}

func main() {
	var seed int64 = 1858
	var check int64
	for round := 0; round < 200; round++ {
		words := make([]string, 0, 20000)
		for b := 0; b < 2000; b++ {
			base := make([]byte, 10)
			for i := range base {
				seed = (seed*1103515245 + 12345) % 2147483648
				base[i] = byte('a' + (seed/65536)%26)
			}
			for i := 1; i <= 10; i++ {
				words = append(words, string(base[:i]))
			}
		}
		got := longestWord(words)
		check = (check*131 + int64(len(got)) + 1) % 1000000007
		for i := 0; i < len(got); i++ {
			check = (check*131 + int64(got[i])) % 1000000007
		}
	}
	fmt.Printf("200 rounds of 20000 words: checksum %d\n", check)
}
