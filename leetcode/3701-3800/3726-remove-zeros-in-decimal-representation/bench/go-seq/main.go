// Bench for LeetCode #3726: the star
// arm on 100000 cases generated in
// the loop, each a 15-digit n (first
// digit 1..9, each later digit zero
// with probability 1/4 in the draw,
// else 1..9), from the LCG seeded
// 3726 (state = (state * 1103515245 +
// 12345) % 2147483648, draw = state /
// 65536), continuing across cases.
// Each case runs the string filter:
// render n, keep non-'0' characters,
// parse back; generation is inside
// the timed region for every
// implementation. The sink folds each
// answer with fold(check, ans) =
// ((check * 131 + ans) % 1000000007 +
// 1000000007) % 1000000007 and prints
// "100000 cases: checksum N".
// Untested: no Go toolchain here.
//
package main

import (
	"fmt"
	"strconv"
	"strings"
)

func removeZeros(n int64) int64 {
	s := strconv.FormatInt(n, 10)
	var kept strings.Builder
	for _, c := range s {
		if c != '0' {
			kept.WriteRune(c)
		}
	}
	ans, _ := strconv.ParseInt(kept.String(), 10, 64)
	return ans
}

func main() {
	var seed int64 = 3726
	next := func() int64 {
		seed = (seed*1103515245 + 12345) % 2147483648
		return seed / 65536
	}
	genN := func(digits int64) int64 {
		n := 1 + next()%9
		for t := int64(1); t < digits; t++ {
			r := next()
			d := 1 + r%9
			if r%4 == 0 {
				d = 0
			}
			n = n*10 + d
		}
		return n
	}
	var check int64 = 0
	for c := 0; c < 100000; c++ {
		n := genN(15)
		check = ((check*131+removeZeros(n))%1000000007 + 1000000007) % 1000000007
	}
	fmt.Printf("100000 cases: checksum %d\n", check)
}
