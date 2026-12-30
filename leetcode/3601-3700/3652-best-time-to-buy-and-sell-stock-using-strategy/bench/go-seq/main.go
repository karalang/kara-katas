// Bench for LeetCode #3652: the star
// arm on 200 cases generated in the
// loop. Each case has n = 20000 days
// drawn from the LCG seeded 3652 --
// state = (state * 1103515245 +
// 12345) % 2147483648, draw = state
// / 65536 -- continuing across cases.
// Per case, in order: k = 2 * (1 +
// draw % 5000), an even window of
// 2..10000 days; then prices uniform
// in 1..100000; then strategy
// uniform in -1..1. The star arm
// sums the base profit, builds the
// first window's gain, and slides it
// across the array with three O(1)
// updates per step, so every case is
// a full generation pass plus a full
// scan and no case can finish early.
// Generation is inside the timed
// region for every implementation.
// The sink folds every answer as
// check = (check * 131 + ans +
// 2000000001) % 1000000007, the
// offset keeping the fold positive
// since |ans| <= 20000 * 100000 =
// 2000000000, and prints "200 cases:
// checksum N".

package main

import "fmt"

func maxProfit(prices []int64,
	strategy []int64, k int64) int64 {
	var base int64
	for i, p := range prices {
		base += strategy[i] * p
	}
	if k < 2 || k > int64(len(prices)) ||
		k%2 != 0 ||
		len(strategy) != len(prices) {
		return base
	}
	half := k / 2
	var gain int64
	for i := int64(0); i < k; i++ {
		gain -= strategy[i] * prices[i]
		if i >= half {
			gain += prices[i]
		}
	}
	bestGain := gain
	if bestGain < 0 {
		bestGain = 0
	}
	for start := int64(1); start <
		int64(len(prices))-k+1; start++ {
		gain += strategy[start-1] *
			prices[start-1]
		gain -= prices[start+half-1]
		gain += prices[start+k-1] -
			strategy[start+k-1]*
				prices[start+k-1]
		if gain > bestGain {
			bestGain = gain
		}
	}
	return base + bestGain
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) %
		2147483648
	return *state / 65536
}

func main() {
	n := 20000
	state := int64(3652)
	var check int64
	for c := 0; c < 200; c++ {
		k := 2 * (1 + nextRandom(&state)%5000)
		prices := make([]int64, 0, n)
		for i := 0; i < n; i++ {
			prices = append(prices,
				1+nextRandom(&state)%100000)
		}
		strategy := make([]int64, 0, n)
		for i := 0; i < n; i++ {
			strategy = append(strategy,
				nextRandom(&state)%3-1)
		}
		ans := maxProfit(prices, strategy, k)
		check = (check*131 + ans +
			2000000001) % 1000000007
	}
	fmt.Printf("200 cases: checksum %d\n",
		check)
}
