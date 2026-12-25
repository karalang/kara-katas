// Bench for LeetCode #3597: the star
// arm on 20 cases of 100000 lowercase
// letters each (the constraint ceiling
// length), generated in the loop.
// Letters are uniform in "a".."z" from
// the LCG seeded 3597 -- state = (state
// * 1103515245 + 12345) % 2147483648,
// draw = state / 65536, letter = "a" +
// draw % 26 -- with the state carried
// across cases, so each case is a fresh
// ceiling-length string and the seen
// set starts empty for every case.
// Generation is inside the timed region
// for every implementation. The sink
// folds every answer as check = (check
// * 131 + got) % 1000000007, folding
// first the segment count, then for
// each segment its length and its
// letter codes ("a" is 1, up to "z" is
// 26), and prints "20 cases: checksum
// N".

package main

import "fmt"

func partitionString(s []byte) []string {
	seen := make(map[string]bool)
	ans := []string{}
	cur := []byte{}
	for _, c := range s {
		cur = append(cur, c)
		if !seen[string(cur)] {
			seen[string(cur)] = true
			ans = append(ans, string(cur))
			cur = cur[:0]
		}
	}
	return ans
}

func fold(check int64, got int64) int64 {
	return (check*131 + got) % 1000000007
}

func foldAns(check int64, ans []string) int64 {
	c := fold(check, int64(len(ans)))
	for _, seg := range ans {
		c = fold(c, int64(len(seg)))
		for i := 0; i < len(seg); i++ {
			c = fold(c, int64(seg[i])-96)
		}
	}
	return c
}

func main() {
	var state int64 = 3597
	var check int64
	for caseNum := 0; caseNum < 20; caseNum++ {
		s := make([]byte, 100000)
		for i := 0; i < 100000; i++ {
			state = (state*1103515245 + 12345) % 2147483648
			k := (state / 65536) % 26
			s[i] = byte(97 + k)
		}
		check = foldAns(check, partitionString(s))
	}
	fmt.Printf("20 cases: checksum %d\n", check)
}
