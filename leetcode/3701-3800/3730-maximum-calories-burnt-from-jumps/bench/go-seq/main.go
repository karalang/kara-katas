// Bench for LeetCode #3730: the star
// arm on 5000 cases generated in the
// loop, each 128 block heights in
// 1..100000, from the LCG seeded 3730
// (state = (state * 1103515245 +
// 12345) % 2147483648, draw = state /
// 65536), continuing across cases.
// Each case sorts a copy and
// alternates largest/smallest
// remaining from the ground;
// generation is inside the timed
// region for every implementation.
// The sink folds each answer with
// fold(check, ans) = ((check * 131 +
// ans) % 1000000007 + 1000000007) %
// 1000000007 and prints "5000 cases:
// checksum N". Untested: no Go
// toolchain here.

package main

import (
	"fmt"
	"sort"
)

func maxCaloriesBurnt(heights []int64) int64 {
	a := make([]int64, len(heights))
	copy(a, heights)
	sort.Slice(a, func(i, j int) bool {
		return a[i] < a[j]
	})
	lo, hi := 0, len(a)-1
	var prev, total int64
	takeMax := true
	for lo <= hi {
		var cur int64
		if takeMax {
			cur = a[hi]
			hi--
		} else {
			cur = a[lo]
			lo++
		}
		diff := prev - cur
		total += diff * diff
		prev = cur
		takeMax = !takeMax
	}
	return total
}

func main() {
	var seed int64 = 3730
	next := func() int64 {
		seed = (seed*1103515245 + 12345) % 2147483648
		return seed / 65536
	}
	var check int64
	for c := 0; c < 5000; c++ {
		heights := make([]int64, 0, 128)
		for t := 0; t < 128; t++ {
			heights = append(heights,
				1+next()%100000)
		}
		check = ((check*131+
			maxCaloriesBurnt(heights))%1000000007 +
			1000000007) % 1000000007
	}
	fmt.Printf("5000 cases: checksum %d\n", check)
}
