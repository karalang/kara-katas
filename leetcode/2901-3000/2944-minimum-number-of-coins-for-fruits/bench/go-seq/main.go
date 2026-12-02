// LeetCode #2944: Minimum Number of Coins for Fruits -- Go mirror of
// coins.kara (★): from the back, each fruit's price plus the cheapest
// next purchase among `i + 1` to `2i + 1`.
package main

import "fmt"

func minimumCoins(prices []int64) int64 {
	n := len(prices)
	cost := make([]int64, n+2)
	for i := n; i >= 1; i-- {
		hi := min(2*i+1, n+1)
		next := cost[hi]
		for j := i + 1; j < hi; j++ {
			next = min(next, cost[j])
		}
		cost[i] = prices[i-1] + next
	}
	return cost[1]
}

var seed int64 = 2944

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	const count, rounds = 1000, 5
	cases := make([][]int64, count)
	for c := range cases {
		cases[c] = make([]int64, 1000)
		for k := range cases[c] {
			cases[c][k] = 1 + nextRandom()%100000
		}
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for _, prices := range cases {
			check = (check*31 + minimumCoins(prices) + round) % 1000000007
		}
	}
	fmt.Printf("%d cases of 1000 fruits, %d rounds: checksum %d\n", count, rounds, check)
}
