// LeetCode #3407 bench -- Go: the star arm (split p at
// its one star, KMP-scan s for the earliest prefix
// occurrence, then KMP-scan the remainder for the suffix)
// on 300 random cases from the LCG: s of 8000..12000
// letters over a..d, pattern parts of 6..9 letters over
// a..d -- long enough that the prefix often never occurs
// and the first scan runs the whole string. The checksum
// folds in each case's answer as 1 or 0.
package main

import (
	"fmt"
	"strings"
)

func kmpEnd(h string, start int64, pat string) int64 {
	n := int64(len(h))
	m := int64(len(pat))
	if m == 0 {
		return start
	}
	lps := make([]int64, m)
	var length int64
	i := int64(1)
	for i < m {
		if pat[i] == pat[length] {
			length++
			lps[i] = length
			i++
		} else if length > 0 {
			length = lps[length-1]
		} else {
			i++
		}
	}
	var j int64
	i2 := start
	for i2 < n {
		if h[i2] == pat[j] {
			i2++
			j++
			if j == m {
				return i2
			}
		} else if j > 0 {
			j = lps[j-1]
		} else {
			i2++
		}
	}
	return -1
}

func hasMatch(s string, p string) bool {
	pre, suf, _ := strings.Cut(p, "*")
	end := kmpEnd(s, 0, pre)
	if end == -1 {
		return false
	}
	return kmpEnd(s, end, suf) != -1
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	letters := "abcd"
	var seed int64 = 3407
	var check int64
	for q := 0; q < 300; q++ {
		n := 8000 + nextRandom(&seed)%4001
		var s strings.Builder
		for i := int64(0); i < n; i++ {
			s.WriteByte(letters[nextRandom(&seed)%4])
		}
		preLen := 6 + nextRandom(&seed)%4
		var p strings.Builder
		for i := int64(0); i < preLen; i++ {
			p.WriteByte(letters[nextRandom(&seed)%4])
		}
		p.WriteByte('*')
		sufLen := 6 + nextRandom(&seed)%4
		for i := int64(0); i < sufLen; i++ {
			p.WriteByte(letters[nextRandom(&seed)%4])
		}
		got := int64(0)
		if hasMatch(s.String(), p.String()) {
			got = 1
		}
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("300 random cases: checksum %d\n", check)
}
