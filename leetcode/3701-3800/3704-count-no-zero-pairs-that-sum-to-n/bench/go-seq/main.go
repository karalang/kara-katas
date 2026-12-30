// Bench for LeetCode #3704: the star arm on
// 200000 cases generated in the loop. The LCG
// seeded 3704 -- state = (state * 1103515245 +
// 12345) % 2147483648, draw = state / 65536 --
// continues across cases, and each case is n =
// 1000000000000000 - draw, just below the 10^15
// ceiling (draw is at most 32767). Each case
// runs the iterative digit DP over carry by
// alive_a by alive_b, least-significant digit
// first: an alive summand may put 1..9 and stay
// alive or (except at position 0) 0 and
// terminate, a dead summand puts only 0, and
// choosing da forces db through the column sum;
// generation is inside the timed region for
// every implementation. The sink folds each
// answer with fold(check, ans), where
// fold(check, v) = (check * 131 + v) %
// 1000000007 -- ans is below 10^15, so the fold
// is exact in i64 -- and prints "200000 cases:
// checksum N".
//

package main

import "fmt"

func countNoZeroPairs(n int64) int64 {
	if n < 2 {
		return 0
	}
	var digits []int64
	t := n
	for t > 0 {
		digits = append(digits, t%10)
		t /= 10
	}
	// State index carry*4 + aliveA*2 + aliveB;
	// both start alive, carry 0.
	var dp [8]int64
	dp[3] = 1
	for pos, d := range digits {
		var next [8]int64
		for carry := int64(0); carry < 2; carry++ {
			for aliveA := int64(0); aliveA < 2; aliveA++ {
				for aliveB := int64(0); aliveB < 2; aliveB++ {
					val := dp[carry*4+aliveA*2+aliveB]
					if val == 0 {
						continue
					}
					daLo := int64(0)
					if aliveA == 1 && pos == 0 {
						daLo = 1
					}
					daHi := int64(1)
					if aliveA == 1 {
						daHi = 10
					}
					for da := daLo; da < daHi; da++ {
						nextA := int64(0)
						if da > 0 {
							nextA = 1
						}
						for carryOut := int64(0); carryOut < 2; carryOut++ {
							db := d + 10*carryOut - carry - da
							if db < 0 || db > 9 {
								continue
							}
							if aliveB == 0 && db != 0 {
								continue
							}
							if aliveB == 1 && pos == 0 && db == 0 {
								continue
							}
							nextB := int64(0)
							if db > 0 {
								nextB = 1
							}
							next[carryOut*4+nextA*2+nextB] += val
						}
					}
				}
			}
		}
		dp = next
	}
	return dp[0] + dp[1] + dp[2] + dp[3]
}

func fold(check, val int64) int64 {
	return (check*131 + val) % 1000000007
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) % 2147483648
	return *state / 65536
}

func main() {
	state := int64(3704)
	var check int64
	for c := 0; c < 200000; c++ {
		n := 1000000000000000 - nextRandom(&state)
		check = fold(check, countNoZeroPairs(n))
	}
	fmt.Printf("200000 cases: checksum %d\n", check)
}
