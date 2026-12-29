// Bench for LeetCode #3621: the star
// arm on 10000 queries, each with n
// near the 10^15 constraint ceiling
// and k in 1..4, generated in the
// loop from the LCG seeded 3621 --
// state = (state * 1103515245 +
// 12345) % 2147483648, draw = state /
// 65536 -- continuing across queries.
// Each query draws four times: the
// first three draws combine base
// 32768 into a 45-bit value v = (r1 *
// 32768 + r2) * 32768 + r3, n =
// 500000000000000 + 14 * v (so n lies
// in [5 * 10^14, 9.92 * 10^14],
// always 49 or 50 bits), and k = 1 +
// r4 % 4, covering every attainable
// positive depth. Generation is
// inside the timed region for every
// implementation. The sink folds
// every answer as check = (check *
// 131 + ans) % 1000000007 and prints
// "10000 cases: checksum N".
//

package main

import (
	"fmt"
	"math/bits"
)

func starDepthSmall(c int64) int64 {
	var d int64
	for c != 1 {
		c = int64(bits.OnesCount64(uint64(c)))
		d++
	}
	return d
}

func popcountDepth(n int64, k int64) int64 {
	if n < 1 || k < 0 {
		return 0
	}
	if k == 0 {
		return 1
	}
	var nbits int64
	for t := n; t > 0; t >>= 1 {
		nbits++
	}
	w := nbits + 1
	comb := make([]int64, w*w)
	for i := int64(0); i < w; i++ {
		comb[i*w] = 1
		comb[i*w+i] = 1
		for j := int64(1); j < i; j++ {
			comb[i*w+j] =
				comb[(i-1)*w+j-1] +
					comb[(i-1)*w+j]
		}
	}
	var ans int64
	for c := int64(1); c < w; c++ {
		if starDepthSmall(c) != k-1 {
			continue
		}
		var ones int64
		pos := nbits
		for pos > 0 {
			pos--
			if (n>>pos)&1 == 1 {
				need := c - ones
				if need >= 0 && need <= pos {
					ans += comb[pos*w+need]
				}
				ones++
				if ones > c {
					break
				}
			}
		}
		if ones == c {
			ans++
		}
	}
	if k == 1 {
		ans--
	}
	return ans
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) %
		2147483648
	return *state / 65536
}

func main() {
	var state int64 = 3621
	var check int64
	for q := 0; q < 10000; q++ {
		r1 := nextRandom(&state)
		r2 := nextRandom(&state)
		r3 := nextRandom(&state)
		v := (r1*32768+r2)*32768 + r3
		n := 500000000000000 + v*14
		k := 1 + nextRandom(&state)%4
		check = (check*131 +
			popcountDepth(n, k)) %
			1000000007
	}
	fmt.Printf("10000 cases: checksum %d\n",
		check)
}
