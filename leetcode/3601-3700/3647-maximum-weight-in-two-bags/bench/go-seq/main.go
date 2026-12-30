// Bench for LeetCode #3647: the star arm
// (reachable load-pair grid, both loads
// scanned downward per item) on 24 cases
// generated in the loop. Each case has 10
// items with weights 70 + draw % 31 and
// capacities w1 = w2 = 300, the capacity
// ceiling, drawn from the LCG seeded 3647
// (state = (state * 1103515245 + 12345) %
// 2147483648, draw = state / 65536),
// continuing across cases. Ten heavy items
// rather than 100 light ones: at 100 items
// the subset sums are so dense that every
// answer saturates at 600 and the sink
// stops discriminating, while 10 items of
// weight 70..100 keep the grid at the full
// 301 x 301 ceiling and the answers spread
// over 520..593, none of them full.
// Generation is inside the timed region for
// every implementation. The sink folds every
// answer as check = (check * 131 + ans) %
// 1000000007 and prints "24 cases: checksum
// N".
//

package main

import "fmt"

func maxWeight(weights []int64, w1 int64,
	w2 int64) int64 {
	stride := w2 + 1
	dp := make([]bool, (w1+1)*stride)
	dp[0] = true
	for _, x := range weights {
		for a := w1; a >= 0; a-- {
			for b := w2; b >= 0; b-- {
				if dp[a*stride+b] {
					if a+x <= w1 {
						dp[(a+x)*stride+b] = true
					}
					if b+x <= w2 {
						dp[a*stride+b+x] = true
					}
				}
			}
		}
	}
	var best int64
	for a := int64(0); a <= w1; a++ {
		for b := int64(0); b <= w2; b++ {
			if dp[a*stride+b] && a+b > best {
				best = a + b
			}
		}
	}
	return best
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) %
		2147483648
	return *state / 65536
}

func main() {
	var state int64 = 3647
	var check int64
	for c := 0; c < 24; c++ {
		weights := []int64{}
		for i := 0; i < 10; i++ {
			weights = append(weights,
				70+nextRandom(&state)%31)
		}
		ans := maxWeight(weights, 300, 300)
		check = (check*131 + ans) % 1000000007
	}
	fmt.Printf("24 cases: checksum %d\n", check)
}
