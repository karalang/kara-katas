// LeetCode #3455 bench -- Go: the star arm (split p into
// three parts, KMP occurrence lists, nearest-combine by binary
// search) on 500 random cases from the LCG: s of 8000..12000
// letters over a..d, pattern parts of 2..5 letters over a..d.
// The checksum folds in each case's answer.
package main

import (
	"fmt"
	"sort"
	"strings"
)

func occurrences(h string, pat string) []int64 {
	n := int64(len(h))
	m := int64(len(pat))
	if m == 0 {
		out := make([]int64, 0, n+1)
		for i := int64(0); i <= n; i++ {
			out = append(out, i)
		}
		return out
	}
	if m > n {
		return nil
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
	var out []int64
	var j int64
	var i2 int64
	for i2 < n {
		if h[i2] == pat[j] {
			i2++
			j++
			if j == m {
				out = append(out, i2-m)
				j = lps[j-1]
			}
		} else if j > 0 {
			j = lps[j-1]
		} else {
			i2++
		}
	}
	return out
}

func shortestMatchingSubstring(s string, p string) int64 {
	parts := strings.Split(p, "*")
	oa := occurrences(s, parts[0])
	ob := occurrences(s, parts[1])
	oc := occurrences(s, parts[2])
	la := int64(len(parts[0]))
	lb := int64(len(parts[1]))
	lc := int64(len(parts[2]))
	best := int64(-1)
	for _, a := range oa {
		bi := sort.Search(len(ob), func(i int) bool { return ob[i] >= a+la })
		if bi >= len(ob) {
			continue
		}
		b := ob[bi]
		ci := sort.Search(len(oc), func(i int) bool { return oc[i] >= b+lb })
		if ci >= len(oc) {
			continue
		}
		cand := oc[ci] + lc - a
		if best == -1 || cand < best {
			best = cand
		}
	}
	return best
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	letters := []byte("abcd")
	var seed int64 = 3455
	var check int64
	for c := 0; c < 500; c++ {
		n := 8000 + nextRandom(&seed)%4001
		s := make([]byte, 0, n)
		for i := int64(0); i < n; i++ {
			s = append(s, letters[nextRandom(&seed)%4])
		}
		var p []byte
		for part := 0; part < 3; part++ {
			if part > 0 {
				p = append(p, '*')
			}
			plen := 2 + nextRandom(&seed)%4
			for j := int64(0); j < plen; j++ {
				p = append(p, letters[nextRandom(&seed)%4])
			}
		}
		check = (check*131 + shortestMatchingSubstring(string(s), string(p))) % 1000000007
	}
	fmt.Printf("500 random cases: checksum %d\n", check)
}
