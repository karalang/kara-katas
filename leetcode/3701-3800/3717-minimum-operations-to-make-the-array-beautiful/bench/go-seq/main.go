// Bench for LeetCode #3717: the star
// arm on 300 cases generated in the
// loop, each an array of length 100
// with values in 1..50 from the LCG
// seeded 3717 (state = (state *
// 1103515245 + 12345) % 2147483648,
// draw = state / 65536), continuing
// across cases. Each case runs the
// sparse DP over reachable ending
// values; generation is inside the
// timed region for every
// implementation. The sink folds each
// answer with fold(check, ans) =
// (check * 131 + ans) % 1000000007 and
// prints "300 cases: checksum N".
// Untested: no Go toolchain here.

package main

import "fmt"

func minOperations(nums []int64) int64 {
	n := len(nums)
	if n <= 1 {
		return 0
	}
	var top int64 = 0
	for i := 0; i < n; i++ {
		if nums[i] > top {
			top = nums[i]
		}
	}
	cap := 2 * top
	vals := []int64{nums[0]}
	costs := []int64{0}
	for i := 1; i < n; i++ {
		x := nums[i]
		var nextVals []int64
		var nextCosts []int64
		for s := 0; s < len(vals); s++ {
			pre := vals[s]
			cur := (x + pre - 1) / pre * pre
			for cur <= cap {
				cost := costs[s] + cur - x
				at := -1
				for t := 0; t < len(nextVals); t++ {
					if nextVals[t] == cur {
						at = t
					}
				}
				if at < 0 {
					nextVals = append(nextVals, cur)
					nextCosts = append(nextCosts, cost)
				} else if cost < nextCosts[at] {
					nextCosts[at] = cost
				}
				cur += pre
			}
		}
		vals = nextVals
		costs = nextCosts
	}
	best := costs[0]
	for s := 1; s < len(costs); s++ {
		if costs[s] < best {
			best = costs[s]
		}
	}
	return best
}

func main() {
	var seed int64 = 3717
	next := func() int64 {
		seed = (seed*1103515245 + 12345) % 2147483648
		return seed / 65536
	}
	var check int64 = 0
	for c := 0; c < 300; c++ {
		a := make([]int64, 0, 100)
		for t := 0; t < 100; t++ {
			a = append(a, 1+next()%50)
		}
		check = (check*131 + minOperations(a)) % 1000000007
	}
	fmt.Printf("300 cases: checksum %d\n", check)
}
