// LeetCode #3458 bench -- Go: the star arm (candidate
// intervals from each letter's first occurrence, expanded
// to cover the last occurrence of every letter met, then
// greedy by right end) on 2000 random block strings from
// the LCG: 4..8 blocks, each 800..1400 copies of one letter
// drawn from a..f, k in 1..4 -- repeated block letters are
// what make some blocks special and others not. The
// checksum folds in each answer.
package main

import (
	"bytes"
	"fmt"
	"sort"
)

func maxSubstringLength(s string, k int64) bool {
	n := int64(len(s))
	var first, last [26]int64
	for c := range first {
		first[c] = n
		last[c] = -1
	}
	for i := 0; i < len(s); i++ {
		c := s[i] - 'a'
		if int64(i) < first[c] {
			first[c] = int64(i)
		}
		last[c] = int64(i)
	}
	var candidates [][2]int64
	for c := 0; c < 26; c++ {
		if last[c] < 0 {
			continue
		}
		i := first[c]
		r := last[c]
		ok := true
		for j := i; j <= r; j++ {
			d := s[j] - 'a'
			if first[d] < i {
				ok = false
				break
			}
			if last[d] > r {
				r = last[d]
			}
		}
		if ok && !(i == 0 && r == n-1) {
			candidates = append(candidates, [2]int64{r, i})
		}
	}
	sort.Slice(candidates, func(a, b int) bool {
		if candidates[a][0] != candidates[b][0] {
			return candidates[a][0] < candidates[b][0]
		}
		return candidates[a][1] < candidates[b][1]
	})
	var count int64
	prevEnd := int64(-1)
	for _, cand := range candidates {
		if cand[1] > prevEnd {
			count++
			prevEnd = cand[0]
		}
	}
	return count >= k
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3458
	var check int64
	for c := 0; c < 2000; c++ {
		blocks := 4 + nextRandom(&seed)%5
		k := 1 + nextRandom(&seed)%4
		var buf []byte
		for b := int64(0); b < blocks; b++ {
			letter := byte('a' + nextRandom(&seed)%6)
			length := int(800 + nextRandom(&seed)%601)
			buf = append(buf, bytes.Repeat([]byte{letter}, length)...)
		}
		got := int64(0)
		if maxSubstringLength(string(buf), k) {
			got = 1
		}
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("2000 random cases: checksum %d\n", check)
}
