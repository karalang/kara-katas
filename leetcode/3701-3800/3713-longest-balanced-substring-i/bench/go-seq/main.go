// Bench for LeetCode #3713: the star arm
// on 120 cases generated in the loop, each a
// 320-character string over 'a'..'f' from
// the LCG seeded 3713 (state = (state *
// 1103515245 + 12345) % 2147483648, draw =
// state / 65536), continuing across cases.
// Each case expands from every left edge
// keeping frequencies, distinct count and
// maximum frequency; generation is inside
// the timed region for every
// implementation. The sink folds each
// answer with fold(check, ans) =
// (check * 131 + ans) % 1000000007 and
// prints "120 cases: checksum N".
// Untested: no Go toolchain here.

package main

import "fmt"

func longestBalanced(s string) int64 {
	cs := []rune(s)
	n := len(cs)
	var best int64 = 0
	for i := 0; i < n; i++ {
		freq := make([]int64, 26)
		var distinct int64 = 0
		var maxFreq int64 = 0
		for j := i; j < n; j++ {
			c := cs[j] - 97
			if freq[c] == 0 {
				distinct++
			}
			freq[c]++
			if freq[c] > maxFreq {
				maxFreq = freq[c]
			}
			length := int64(j - i + 1)
			if maxFreq*distinct == length && length > best {
				best = length
			}
		}
	}
	return best
}

func main() {
	letters := "abcdefghijklmnopqrstuvwxyz"
	var seed int64 = 3713
	next := func() int64 {
		seed = (seed*1103515245 + 12345) % 2147483648
		return seed / 65536
	}
	var check int64 = 0
	for c := 0; c < 120; c++ {
		buf := make([]byte, 0, 320)
		for t := 0; t < 320; t++ {
			buf = append(buf, letters[next()%6])
		}
		check = (check*131 + longestBalanced(string(buf))) % 1000000007
	}
	fmt.Printf("120 cases: checksum %d\n", check)
}
