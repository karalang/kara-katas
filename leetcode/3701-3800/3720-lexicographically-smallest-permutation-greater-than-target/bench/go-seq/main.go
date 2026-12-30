// Bench for LeetCode #3720: the star
// arm on 2000 cases generated in the
// loop, each an s and then a target of
// 300 letters over 'a'..'z' from the LCG
// seeded 3720 (state = (state *
// 1103515245 + 12345) % 2147483648, draw
// = state / 65536), continuing across
// cases. Each case walks the equal
// prefix keeping letter counts and the
// last feasible pivot, then emits the
// pivot answer; generation is inside the
// timed region for every implementation.
// The sink folds each answer string with
// fold_str (fold(check, len), then
// fold(acc, code) per character, fold(c,
// v) = (c * 131 + v) % 1000000007) and
// prints "2000 cases: checksum N".
// Untested: no Go toolchain here.

package main

import "fmt"

func smallestPermutationGreater(s, target []byte) []byte {
	var counts [26]int64
	for _, ch := range s {
		counts[ch-'a']++
	}
	bestPos := -1
	bestChar := 0
	for i := 0; i < len(target); i++ {
		t := int(target[i] - 'a')
		c := t + 1
		for c < 26 && counts[c] == 0 {
			c++
		}
		if c < 26 {
			bestPos = i
			bestChar = c
		}
		if counts[t] == 0 {
			break
		}
		counts[t]--
	}
	if bestPos < 0 {
		return nil
	}
	var rest [26]int64
	for _, ch := range s {
		rest[ch-'a']++
	}
	for i := 0; i < bestPos; i++ {
		rest[target[i]-'a']--
	}
	rest[bestChar]--
	out := make([]byte, 0, len(s))
	out = append(out, target[:bestPos]...)
	out = append(out, byte('a'+bestChar))
	for c := 0; c < 26; c++ {
		for t := int64(0); t < rest[c]; t++ {
			out = append(out, byte('a'+c))
		}
	}
	return out
}

func main() {
	var seed int64 = 3720
	next := func() int64 {
		seed = (seed*1103515245 + 12345) % 2147483648
		return seed / 65536
	}
	gen := func() []byte {
		s := make([]byte, 0, 300)
		for i := 0; i < 300; i++ {
			s = append(s, byte('a'+next()%26))
		}
		return s
	}
	var check int64 = 0
	for c := 0; c < 2000; c++ {
		s := gen()
		target := gen()
		ans := smallestPermutationGreater(s, target)
		check = (check*131 + int64(len(ans))) % 1000000007
		for _, ch := range ans {
			check = (check*131 + int64(ch)) % 1000000007
		}
	}
	fmt.Printf("2000 cases: checksum %d\n", check)
}
