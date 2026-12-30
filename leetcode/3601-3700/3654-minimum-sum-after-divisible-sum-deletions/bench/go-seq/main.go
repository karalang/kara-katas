// Bench for LeetCode #3654: the star
// arm on 120 cases generated in the
// loop. Each case has n = 25000 values
// drawn from the LCG seeded 3654 --
// state = (state * 1103515245 + 12345)
// % 2147483648, draw = state / 65536 --
// continuing across cases. The first
// draw of a case sets k = 500 + draw %
// 1000, so k varies between 500 and
// 1499 and no implementation can
// specialize the remainder operation to
// a constant divisor; each value is
// then 1 + draw % 1000000, which the
// draw's range caps at 32768. Answers
// land in the thousands to tens of
// thousands: the remainder table is
// small enough to stay hot, and the
// work is the per-element remainder and
// table fall, on top of the same
// generation loop every implementation
// runs. Generation is inside the timed
// region for every implementation. The
// sink folds every answer as check =
// (check * 131 + ans) % 1000000007 and
// prints "120 cases: checksum N".

package main

import "fmt"

func minArraySum(nums []int64, k int64) int64 {
	if k < 1 {
		return -1
	}
	dp := make([]int64, k)
	for i := range dp {
		dp[i] = 400000000000000
	}
	dp[0] = 0
	var cur int64
	for _, x := range nums {
		cur += x
		r := cur % k
		if dp[r] < cur {
			cur = dp[r]
		}
		dp[r] = cur
	}
	return cur
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) % 2147483648
	return *state / 65536
}

func main() {
	state := int64(3654)
	var check int64
	for c := 0; c < 120; c++ {
		k := 500 + nextRandom(&state)%1000
		nums := make([]int64, 0, 25000)
		for i := 0; i < 25000; i++ {
			nums = append(nums,
				1+nextRandom(&state)%1000000)
		}
		ans := minArraySum(nums, k)
		check = (check*131 + ans) % 1000000007
	}
	fmt.Printf("120 cases: checksum %d\n", check)
}
