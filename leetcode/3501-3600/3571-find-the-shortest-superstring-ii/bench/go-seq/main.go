// LeetCode #3571 bench -- Go: the star
// arm (KMP automaton overlap in both
// directions, containment first) on
// 20000 pairs of length-100 strings
// over a 4-letter alphabet, generated
// in the loop from the LCG (seed 3571,
// continuing across pairs): s1's 100
// letters, then s2's, each 'a' plus a
// draw modulo 4. Generation is inside
// the timed region for every
// implementation. The checksum folds
// in every result as its length, then
// each letter's character code, every
// step folding as check = (check * 131
// + got) % 1000000007.

package main

import (
	"fmt"
	"strings"
)

func kmpOverlap(text, pat string) int {
	m := len(pat)
	pi := make([]int, m)
	k := 0
	for i := 1; i < m; i++ {
		for k > 0 && pat[i] != pat[k] {
			k = pi[k-1]
		}
		if pat[i] == pat[k] {
			k++
		}
		pi[i] = k
	}
	state := 0
	for i := 0; i < len(text); i++ {
		for state > 0 && text[i] != pat[state] {
			state = pi[state-1]
		}
		if text[i] == pat[state] {
			state++
		}
		if state == m {
			state = pi[state-1]
		}
	}
	return state
}

func shortestSuperstring(s1, s2 string) string {
	if strings.Contains(s1, s2) ||
		strings.Contains(s2, s1) {
		if len(s1) >= len(s2) {
			return s1
		}
		return s2
	}
	o12 := kmpOverlap(s1, s2)
	o21 := kmpOverlap(s2, s1)
	if o12 >= o21 {
		return s1 + s2[o12:]
	}
	return s2 + s1[o21:]
}

func foldCheck(check, got int64) int64 {
	return (check*131 + got) % 1000000007
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) %
		2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3571
	var check int64
	for c := 0; c < 20000; c++ {
		s1 := make([]byte, 100)
		for i := range s1 {
			s1[i] = byte(97 + nextRandom(&seed)%4)
		}
		s2 := make([]byte, 100)
		for i := range s2 {
			s2[i] = byte(97 + nextRandom(&seed)%4)
		}
		got := shortestSuperstring(
			string(s1), string(s2))
		check = foldCheck(check, int64(len(got)))
		for i := 0; i < len(got); i++ {
			check = foldCheck(check, int64(got[i]))
		}
	}
	fmt.Printf("20000 cases: checksum %d\n", check)
}
