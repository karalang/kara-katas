// LeetCode #2952: Minimum Number of Coins to be Added -- Go mirror of
// coins.kara (★): greedy over the coins sorted, a coin of reach + 1
// added whenever the next coin leaves a gap.
package main

import (
	"fmt"
	"slices"
)

func minimumAddedCoins(coins []int64, target int64) int64 {
	sorted := slices.Clone(coins)
	slices.Sort(sorted)
	var reach, added int64
	i := 0
	for reach < target {
		if i < len(sorted) && sorted[i] <= reach+1 {
			reach += sorted[i]
			i++
		} else {
			reach += reach + 1
			added++
		}
	}
	return added
}

var seed int64 = 2952

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	const count, rounds = 20000, 10
	coins := make([][]int64, count)
	targets := make([]int64, count)
	for c := range coins {
		coins[c] = make([]int64, 500)
		for k := range coins[c] {
			a := nextRandom()
			coins[c][k] = 1 + (a*32768+nextRandom())%100000
		}
		a := nextRandom()
		targets[c] = 1 + (a*32768+nextRandom())%1000000000
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for c := range coins {
			check = (check*31 + minimumAddedCoins(coins[c], targets[c]) + round) % 1000000007
		}
	}
	fmt.Printf("%d purses of 500 coins, %d rounds: checksum %d\n", count, rounds, check)
}
