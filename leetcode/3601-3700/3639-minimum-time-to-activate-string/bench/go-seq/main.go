// Bench for LeetCode #3639: the star
// arm on 10 queries, each at the
// constraint ceiling of n = 100000,
// generated in the loop from the LCG
// seeded 3639 -- state = (state *
// 1103515245 + 12345) % 2147483648,
// draw = state / 65536 -- continuing
// across queries. Each query draws k
// first, from two draws as 900000000
// + (hi * 32768 + lo) % 100000000, so
// k lies in 900000000..999999999,
// near the top of its constraint
// range, then builds order by taking
// positions from the two ends inward:
// at each step a draw chooses the
// leftmost or rightmost remaining
// position. Starring from the ends
// keeps the valid substrings growing
// slowly -- the unstarred middle is
// one interval -- so the answer lands
// near t = 10000 rather than at the
// first star, while the backward walk
// still un-stars about 90000
// positions per query. The string s
// is "a" repeated 100000 times, built
// once, since only its length
// matters. Generation is inside the
// timed region for every
// implementation. The sink folds
// every answer as check = (check *
// 131 + answer + 1) % 1000000007 and
// prints "10 cases: checksum N".
//

package main

import (
	"fmt"
	"strings"
)

func minTime(s string, order []int64, k int64) int64 {
	n := int64(len(s))
	total := n * (n + 1) / 2
	if k > total {
		return -1
	}
	left := make([]int64, n)
	right := make([]int64, n)
	for i := int64(0); i < n; i++ {
		left[i] = i - 1
		right[i] = i + 1
	}
	valid := total
	ans := n - 1
	for t := n - 1; t > 0; t-- {
		i := order[t]
		l := left[i]
		r := right[i]
		valid -= (i - l) * (r - i)
		if l >= 0 {
			right[l] = r
		}
		if r < n {
			left[r] = l
		}
		if valid >= k {
			ans = t - 1
		} else {
			return ans
		}
	}
	return ans
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) %
		2147483648
	return *state / 65536
}

func main() {
	s := strings.Repeat("a", 100000)
	var state int64 = 3639
	var check int64
	for q := 0; q < 10; q++ {
		hi := nextRandom(&state)
		lo := nextRandom(&state)
		k := 900000000 + (hi*32768+lo)%100000000
		order := make([]int64, 0, 100000)
		var leftEnd int64
		rightEnd := int64(99999)
		for t := 0; t < 100000; t++ {
			side := nextRandom(&state) % 2
			if side == 0 || leftEnd == rightEnd {
				order = append(order, leftEnd)
				leftEnd++
			} else {
				order = append(order, rightEnd)
				rightEnd--
			}
		}
		got := minTime(s, order, k)
		check = (check*131 + got + 1) % 1000000007
	}
	fmt.Printf("10 cases: checksum %d\n", check)
}
