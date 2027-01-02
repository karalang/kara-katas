// Bench for LeetCode #3734: the star
// arm on 2000 cases generated in the
// loop, each an s built as a drawn half
// of 150 letters over 'a'..'z' plus its
// reverse (length 300, always
// palindromic-permutable, so the arm
// does its full match/pivot work rather
// than exiting on odd counts) and then a
// target of 300 letters over 'a'..'z',
// from the LCG seeded 3734 (state =
// (state * 1103515245 + 12345) %
// 2147483648, draw = state / 65536),
// continuing across cases. Generation
// is inside the timed region for every
// implementation. The sink folds each
// answer string with fold_str
// (fold(check, len), then fold(acc, code)
// per character, fold(c, v) = (c * 131 +
// v) % 1000000007) and prints "2000
// cases: checksum N".
// Untested: no Go toolchain here.

package main

import "fmt"

func buildPalindrome(half []byte, midCode int) []byte {
	out := make([]byte, 0, 2*len(half)+1)
	out = append(out, half...)
	if midCode >= 0 {
		out = append(out, byte('a'+midCode))
	}
	for i := len(half) - 1; i >= 0; i-- {
		out = append(out, half[i])
	}
	return out
}

func greaterThan(a, b []byte) bool {
	for i := 0; i < len(a); i++ {
		if a[i] != b[i] {
			return a[i] > b[i]
		}
	}
	return false
}

func smallestPalindromicPermutationGreater(s, target []byte) []byte {
	var counts [26]int64
	for _, ch := range s {
		counts[ch-'a']++
	}
	odd := 0
	midCode := -1
	for c := 0; c < 26; c++ {
		if counts[c]%2 == 1 {
			odd++
			midCode = c
		}
	}
	if odd > 1 {
		return nil
	}
	var half [26]int64
	for c := 0; c < 26; c++ {
		half[c] = counts[c] / 2
	}
	m := len(s) / 2
	var prefCounts [26]int64
	for i := 0; i < m; i++ {
		prefCounts[target[i]-'a']++
	}
	matchOk := true
	for c := 0; c < 26; c++ {
		if prefCounts[c] != half[c] {
			matchOk = false
		}
	}
	if matchOk {
		cand := buildPalindrome(target[:m], midCode)
		if greaterThan(cand, target) {
			return cand
		}
	}
	rest := half
	bestPos := -1
	bestChar := 0
	for i := 0; i < m; i++ {
		t := int(target[i] - 'a')
		c := t + 1
		for c < 26 && rest[c] == 0 {
			c++
		}
		if c < 26 {
			bestPos = i
			bestChar = c
		}
		if rest[t] == 0 {
			break
		}
		rest[t]--
	}
	if bestPos < 0 {
		return nil
	}
	suffix := half
	for i := 0; i < bestPos; i++ {
		suffix[target[i]-'a']--
	}
	suffix[bestChar]--
	h := make([]byte, 0, m)
	h = append(h, target[:bestPos]...)
	h = append(h, byte('a'+bestChar))
	for c := 0; c < 26; c++ {
		for t := int64(0); t < suffix[c]; t++ {
			h = append(h, byte('a'+c))
		}
	}
	return buildPalindrome(h, midCode)
}

func main() {
	var seed int64 = 3734
	next := func() int64 {
		seed = (seed*1103515245 + 12345) % 2147483648
		return seed / 65536
	}
	gen := func(length int) []byte {
		s := make([]byte, 0, length)
		for i := 0; i < length; i++ {
			s = append(s, byte('a'+next()%26))
		}
		return s
	}
	var check int64 = 0
	for c := 0; c < 2000; c++ {
		half := gen(150)
		s := make([]byte, 0, 300)
		s = append(s, half...)
		for i := len(half) - 1; i >= 0; i-- {
			s = append(s, half[i])
		}
		target := gen(300)
		ans := smallestPalindromicPermutationGreater(s, target)
		check = (check*131 + int64(len(ans))) % 1000000007
		for _, ch := range ans {
			check = (check*131 + int64(ch)) % 1000000007
		}
	}
	fmt.Printf("2000 cases: checksum %d\n", check)
}
