// LeetCode #2969: Minimum Number of Coins for Fruits II -- Go mirror of
// coins.kara (★): best[i] from the right as fruit i's price plus the
// cheapest next purchase in i + 1 ..= 2i + 2, the window's minimum kept
// in a deque on a slice of n + 1 slots, its front growing downward.
package main

import "fmt"

func minimumCoins(prices []int64) int64 {
	n := len(prices)
	best := make([]int64, n+1)
	window := make([]int, n+1)
	front, back := n, n
	window[n] = n
	for i := n - 1; i >= 0; i-- {
		reach := min(2*i+2, n)
		for front <= back && window[back] > reach {
			back--
		}
		j := n
		if front <= back {
			j = window[back]
		}
		best[i] = prices[i] + best[j]
		for front <= back && best[window[front]] >= best[i] {
			front++
		}
		front--
		window[front] = i
	}
	return best[0]
}

var seed int64 = 2969

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	const count, rounds = 200, 5
	cases := make([][]int64, count)
	for c := range cases {
		cases[c] = make([]int64, 10000)
		for i := range cases[c] {
			hi := nextRandom()
			cases[c][i] = 1 + (hi*32768+nextRandom())%100000
		}
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for _, prices := range cases {
			check = (check*31 + minimumCoins(prices) + round) % 1000000007
		}
	}
	fmt.Printf("%d lists of 10000 prices, %d rounds: checksum %d\n", count, rounds, check)
}
