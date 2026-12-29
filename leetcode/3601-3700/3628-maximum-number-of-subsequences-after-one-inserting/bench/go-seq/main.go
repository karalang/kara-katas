// Bench for LeetCode #3628: the star
// arm on 20 queries, each a
// 100000-character uppercase string
// (the constraint ceiling) generated in
// the loop from the LCG seeded 3628 --
// state = (state * 1103515245 + 12345)
// % 2147483648, draw = state / 65536 --
// continuing across queries. Each
// character is 'A' + draw % 26, one
// draw per character, so about a
// twenty-sixth of the string is each of
// 'L', 'C' and 'T' and the answers run
// near 10^10, past the checksum
// modulus. Generation is inside the
// timed region for every
// implementation. The sink folds every
// answer as check = (check * 131 + got
// % 1000000007) % 1000000007, reducing
// got first, and prints "20 cases:
// checksum N".
//

package main

import "fmt"

func lctSubsequences(s string) int64 {
	var r int64
	for i := 0; i < len(s); i++ {
		if s[i] == 'T' {
			r++
		}
	}
	var l, lc, ct, lct, bestC int64
	for i := 0; i < len(s); i++ {
		if l*r > bestC {
			bestC = l * r
		}
		if s[i] == 'L' {
			l++
		} else if s[i] == 'C' {
			lc += l
			ct += r
		} else if s[i] == 'T' {
			lct += lc
			r--
		}
	}
	if l*r > bestC {
		bestC = l * r
	}
	gain := ct
	if lc > gain {
		gain = lc
	}
	if bestC > gain {
		gain = bestC
	}
	return lct + gain
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) %
		2147483648
	return *state / 65536
}

func main() {
	var state int64 = 3628
	var check int64
	for q := 0; q < 20; q++ {
		cs := make([]byte, 0, 100000)
		for i := 0; i < 100000; i++ {
			r := nextRandom(&state)
			cs = append(cs,
				byte('A'+r%26))
		}
		check = (check*131 +
			lctSubsequences(string(cs))%
				1000000007) % 1000000007
	}
	fmt.Printf("20 cases: checksum %d\n", check)
}
