// Bench for LeetCode #3653: the star
// arm on 120 cases generated in the
// loop. Each case has n = 1000 and
// q = 1000 (both at the constraint
// ceiling) drawn from the LCG seeded
// 3653 -- state = (state * 1103515245
// + 12345) % 2147483648, draw =
// state / 65536 -- continuing across
// cases. First nums, uniform in
// 1..10^9. Then each query: l uniform
// in 0..999, r uniform in l..999, k
// uniform in 1..16 (narrow strides, so
// a query hits a few dozen elements on
// average and the simulation does real
// work), v uniform in 1..100000.
// Generation is inside the timed
// region for every implementation.
// The sink folds every answer as
// check = (check * 131 + ans) %
// 1000000007 and prints "120 cases:
// checksum N".

package main

import "fmt"

func xorAfterQueries(nums []int64,
	queries [][4]int64) int64 {
	if len(nums) == 0 {
		return 0
	}
	a := make([]int64, len(nums))
	copy(a, nums)
	for _, q := range queries {
		l, r, k, v := q[0], q[1], q[2], q[3]
		for idx := l; idx <= r; idx += k {
			a[idx] = (a[idx] * v) % 1000000007
		}
	}
	var ans int64
	for _, x := range a {
		ans ^= x
	}
	return ans
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) % 2147483648
	return *state / 65536
}

func main() {
	state := int64(3653)
	var check int64
	for c := 0; c < 120; c++ {
		nums := make([]int64, 0, 1000)
		for i := 0; i < 1000; i++ {
			nums = append(nums,
				1+nextRandom(&state)%1000000000)
		}
		queries := make([][4]int64, 0, 1000)
		for j := 0; j < 1000; j++ {
			l := nextRandom(&state) % 1000
			r := l + nextRandom(&state)%(1000-l)
			k := 1 + nextRandom(&state)%16
			v := 1 + nextRandom(&state)%100000
			queries = append(queries,
				[4]int64{l, r, k, v})
		}
		ans := xorAfterQueries(nums, queries)
		check = (check*131 + ans) % 1000000007
	}
	fmt.Printf("120 cases: checksum %d\n", check)
}
