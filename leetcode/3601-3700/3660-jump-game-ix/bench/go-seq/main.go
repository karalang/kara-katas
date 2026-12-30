// Bench for LeetCode #3660: the star
// arm on 120 cases generated in the
// loop. Each case has n = 25000 values
// drawn from the LCG seeded 3660 --
// state = (state * 1103515245 + 12345)
// % 2147483648, draw = state / 65536 --
// continuing across cases. The first
// draw of a case picks the shape by
// its parity, 60 cases each: even,
// values uniform in 1..1000, where a
// deep dip bridges nearly everything
// to near the maximum; odd, values
// 1 + i + draw % 7, ascending with
// local dips, where most indices
// answer near their own value and the
// prefix maximum rarely exceeds the
// suffix minimum by much. Either way
// the whole array is scanned twice --
// prefix maxima left to right, then
// the answer right to left against the
// suffix minimum -- and every answer
// element is folded into the sink, so
// no case exits early. Generation is
// inside the timed region for every
// implementation. The sink folds each
// answer element in order as check =
// (check * 131 + ans[i]) % 1000000007
// and prints "120 cases: checksum N".

package main

import "fmt"

func jumpGameIx(nums []int64) []int64 {
	n := len(nums)
	if n == 0 {
		return []int64{}
	}
	pre := make([]int64, 0, n)
	best := nums[0]
	for _, x := range nums {
		if x > best {
			best = x
		}
		pre = append(pre, best)
	}
	ans := make([]int64, n)
	ans[n-1] = pre[n-1]
	suf := nums[n-1]
	for i := n - 2; i >= 0; i-- {
		if pre[i] > suf {
			ans[i] = ans[i+1]
		} else {
			ans[i] = pre[i]
		}
		if nums[i] < suf {
			suf = nums[i]
		}
	}
	return ans
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) % 2147483648
	return *state / 65536
}

func main() {
	state := int64(3660)
	var check int64
	for c := 0; c < 120; c++ {
		ascending := nextRandom(&state)%2 == 1
		nums := make([]int64, 0, 25000)
		for i := int64(0); i < 25000; i++ {
			draw := nextRandom(&state)
			if ascending {
				nums = append(nums, 1+i+draw%7)
			} else {
				nums = append(nums, 1+draw%1000)
			}
		}
		for _, v := range jumpGameIx(nums) {
			check = (check*131 + v) % 1000000007
		}
	}
	fmt.Printf("120 cases: checksum %d\n", check)
}
