// Bench for LeetCode #3592: the star arm on
// 10000 cases of n = 100 (the constraint
// ceiling), generated in the loop: for case
// c, denomination d is a coin when (d * 37 +
// c * 101) % 11 < 3 (about 27 of the 100
// denominations, a different set per case),
// its ways are computed with the coin-outer
// knapsack, and every tenth case has its
// last entry bumped by one, which either
// forces a coin 100 or makes the case
// impossible, depending on whether 100 was
// already a coin. Generation is inside the
// timed region for every implementation, so
// the generation knapsack and the star arm's
// reconstruction knapsack do comparable work.
// The sink folds every answer list as check =
// (check * 131 + (len + 1)) % 1000000007 and
// then check = (check * 131 + coin) %
// 1000000007 per coin, and prints "10000
// cases: checksum N".

package main

import "fmt"

func findCoins(numWays []int64) []int64 {
	n := len(numWays)
	dp := make([]int64, n+1)
	dp[0] = 1
	coins := []int64{}
	for i := 1; i <= n; i++ {
		gap := numWays[i-1] - dp[i]
		if gap == 1 {
			coins = append(coins, int64(i))
			for a := i; a <= n; a++ {
				dp[a] += dp[a-i]
			}
		} else if gap != 0 {
			return []int64{}
		}
	}
	return coins
}

func main() {
	var check int64
	for c := int64(0); c < 10000; c++ {
		dp := make([]int64, 101)
		dp[0] = 1
		for d := int64(1); d <= 100; d++ {
			if (d*37+c*101)%11 < 3 {
				for a := d; a <= 100; a++ {
					dp[a] += dp[a-d]
				}
			}
		}
		ways := make([]int64, 100)
		copy(ways, dp[1:])
		if c%10 == 9 {
			ways[99] += 1
		}
		got := findCoins(ways)
		check = (check*131 + int64(len(got)) + 1) % 1000000007
		for _, coin := range got {
			check = (check*131 + coin) % 1000000007
		}
	}
	fmt.Printf("10000 cases: checksum %d\n", check)
}
