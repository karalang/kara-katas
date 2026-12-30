// Bench for LeetCode #3656: the star
// arm on 60 cases generated in the
// loop. Each case has n = 20000
// degrees drawn from the LCG seeded
// 3656 -- state = (state * 1103515245
// + 12345) % 2147483648, draw = state
// / 65536 -- continuing across cases,
// each degree draw % 1000. If a case's
// degree sum is odd, its first degree
// is bumped by one during generation,
// so no case exits early on parity:
// every case pays the descending sort
// and the full Erdos-Gallai scan, and
// in fact every case is graphical
// (degrees capped at 1000 on 20000
// vertices leave every inequality
// slack), so the sink folds sixty 1s.
// Generation is inside the timed
// region for every implementation. The
// sink folds every answer as check =
// (check * 131 + (ans ? 1 : 0)) %
// 1000000007 and prints "60 cases:
// checksum N".

package main

import (
	"fmt"
	"sort"
)

func simpleGraphExists(degrees []int64) bool {
	n := int64(len(degrees))
	var total int64
	for _, x := range degrees {
		if x < 0 {
			return false
		}
		total += x
	}
	if total%2 != 0 {
		return false
	}
	d := make([]int64, len(degrees))
	copy(d, degrees)
	sort.Slice(d, func(a, b int) bool {
		return d[a] > d[b]
	})
	var lhs int64
	suffix1 := total
	var suffix2 int64
	i := n - 1
	for k := int64(1); k <= n; k++ {
		lhs += d[k-1]
		suffix1 -= d[k-1]
		for i >= 0 && d[i] < k {
			suffix2 += d[i]
			i--
		}
		var rhs int64
		if i-k+1 > 0 {
			rhs = k*(k-1) + (i-k+1)*k + suffix2
		} else {
			rhs = k*(k-1) + suffix1
		}
		if lhs > rhs {
			return false
		}
	}
	return true
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) % 2147483648
	return *state / 65536
}

func main() {
	state := int64(3656)
	var check int64
	for c := 0; c < 60; c++ {
		degrees := make([]int64, 0, 20000)
		var total int64
		for i := 0; i < 20000; i++ {
			d := nextRandom(&state) % 1000
			total += d
			degrees = append(degrees, d)
		}
		if total%2 != 0 {
			degrees[0]++
		}
		var bit int64
		if simpleGraphExists(degrees) {
			bit = 1
		}
		check = (check*131 + bit) % 1000000007
	}
	fmt.Printf("60 cases: checksum %d\n", check)
}
