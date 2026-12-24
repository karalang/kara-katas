// LeetCode #2403 bench -- Go: the star arm (bottom-up DP over
// the killed set, gain = 1 + popcount(mask)) on 200 random cases from the LCG, 12 monsters each, powers 1..1000000.
package main

import (
	"fmt"
	"math/bits"
)

func minimumTime(power []int64) int64 {
	n := len(power)
	dp := make([]int64, 1<<n)
	for mask := range dp {
		dp[mask] = 1 << 62
	}
	dp[0] = 0
	for mask := 0; mask < len(dp); mask++ {
		gain := int64(bits.OnesCount(uint(mask))) + 1
		for i := 0; i < n; i++ {
			if mask&(1<<i) == 0 {
				wait := (power[i] + gain - 1) / gain
				next := mask | (1 << i)
				if dp[mask]+wait < dp[next] {
					dp[next] = dp[mask] + wait
				}
			}
		}
	}
	return dp[len(dp)-1]
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 2403
	var check int64
	for c := 0; c < 200; c++ {
		power := make([]int64, 0, 12)
		for i := 0; i < 12; i++ {
			power = append(power, 1+nextRandom(&seed)%1000000)
		}
		got := minimumTime(power)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("200 random cases: checksum %d\n", check)
}
