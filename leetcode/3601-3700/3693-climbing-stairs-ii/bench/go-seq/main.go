// Bench for LeetCode #3693: the star arm on
// 20 cases generated in the loop. The LCG
// seeded 3693 -- state = (state * 1103515245 +
// 12345) % 2147483648, draw = state / 65536 --
// continues across cases, and each case is a
// staircase of 100000 steps, the constraint
// ceiling, each landing cost 1 + draw % 10000
// after one LCG step, so costs span the full
// 1..10000 range and the optimum mixes jump
// lengths to skip expensive steps. Each case
// runs the rolling three-value DP over the
// generated array; generation is inside the
// timed region for every implementation. The
// sink folds each answer as fold(check,
// answer), where fold(check, v) = (check *
// 131 + v) % 1000000007, and prints "20
// cases: checksum N".
//

package main

import "fmt"

func climbStairsII(n int64, costs []int64) int64 {
	steps := n
	if steps > int64(len(costs)) {
		steps = int64(len(costs))
	}
	if steps <= 0 {
		return 0
	}
	const inf = int64(1) << 62
	prev1 := int64(0)
	prev2 := inf
	prev3 := inf
	for j := int64(1); j <= steps; j++ {
		best := prev1 + 1
		if prev2+4 < best {
			best = prev2 + 4
		}
		if prev3+9 < best {
			best = prev3 + 9
		}
		cur := costs[j-1] + best
		prev3 = prev2
		prev2 = prev1
		prev1 = cur
	}
	return prev1
}

func fold(check, val int64) int64 {
	return (check*131 + val) % 1000000007
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) % 2147483648
	return *state / 65536
}

func main() {
	state := int64(3693)
	var check int64
	for c := 0; c < 20; c++ {
		costs := make([]int64, 0, 100000)
		for i := 0; i < 100000; i++ {
			costs = append(costs,
				1+nextRandom(&state)%10000)
		}
		ans := climbStairsII(
			int64(len(costs)), costs)
		check = fold(check, ans)
	}
	fmt.Printf("20 cases: checksum %d\n", check)
}
