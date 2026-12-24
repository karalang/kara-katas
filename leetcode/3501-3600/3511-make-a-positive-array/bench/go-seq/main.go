// LeetCode #3511 bench -- Go: the star arm
// (prefix sums, collect bad length-3/4/5
// windows as (right, left) intervals, sort,
// greedy right-end hitting) on 20 random cases
// of 100000 values in -1000000000..=1000000000
// from the LCG (seed 3511; each value combining
// two LCG outputs). Generation is inside the
// timed region. The checksum folds in every
// answer.
package main

import (
	"fmt"
	"sort"
)

func makePositive(nums []int64) int64 {
	n := int64(len(nums))
	pref := make([]int64, len(nums)+1)
	for i, x := range nums {
		pref[i+1] = pref[i] + x
	}
	type interval struct{ right, left int64 }
	var bad []interval
	for _, length := range []int64{3, 4, 5} {
		if length <= n {
			for start := int64(0); start+length <= n; start++ {
				if pref[start+length]-pref[start] <= 0 {
					bad = append(bad, interval{start + length - 1, start})
				}
			}
		}
	}
	sort.Slice(bad, func(i, j int) bool {
		if bad[i].right != bad[j].right {
			return bad[i].right < bad[j].right
		}
		return bad[i].left < bad[j].left
	})
	var ops int64
	var last int64 = -1
	for _, p := range bad {
		if last < p.left {
			ops++
			last = p.right
		}
	}
	return ops
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func nextBig(seed *int64) int64 {
	hi := nextRandom(seed)
	lo := nextRandom(seed)
	return (hi*32768+lo)%2000000001 - 1000000000
}

func main() {
	var seed int64 = 3511
	var check int64
	for c := 0; c < 20; c++ {
		nums := make([]int64, 100000)
		for i := range nums {
			nums[i] = nextBig(&seed)
		}
		check = (check*131 + makePositive(nums)) % 1000000007
	}
	fmt.Printf("20 random cases: checksum %d\n", check)
}
