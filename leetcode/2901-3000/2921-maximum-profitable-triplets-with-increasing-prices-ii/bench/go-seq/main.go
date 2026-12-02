// LeetCode #2921: Maximum Profitable Triplets With Increasing Prices II
// -- the bench's Go mirror (see ../triplets.kara).
package main

import "fmt"

const top = 5000

var seed int64 = 2921

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func raise(tree []int64, at, value int64) {
	for i := at; i < int64(len(tree)); i += i & -i {
		tree[i] = max(tree[i], value)
	}
}

func bestUpto(tree []int64, at int64) int64 {
	var best int64
	for i := at; i > 0; i -= i & -i {
		best = max(best, tree[i])
	}
	return best
}

func maxProfit(prices, profits []int64) int64 {
	n := len(prices)
	left := make([]int64, n)
	below := make([]int64, top+1)
	for i := 0; i < n; i++ {
		left[i] = bestUpto(below, prices[i]-1)
		raise(below, prices[i], profits[i])
	}
	above := make([]int64, top+1)
	best := int64(-1)
	for i := n - 1; i >= 0; i-- {
		right := bestUpto(above, top-prices[i])
		if left[i] > 0 && right > 0 {
			best = max(best, left[i]+profits[i]+right)
		}
		raise(above, top+1-prices[i], profits[i])
	}
	return best
}

func main() {
	const count, rounds, n = 10, 8, 50000
	prices := make([][]int64, count)
	profits := make([][]int64, count)
	for c := 0; c < count; c++ {
		prices[c] = make([]int64, n)
		for i := range prices[c] {
			prices[c][i] = 1 + nextRandom()%5000
		}
		profits[c] = make([]int64, n)
		for i := range profits[c] {
			hi := nextRandom()
			profits[c][i] = 1 + (hi*32768+nextRandom())%1000000
		}
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for c := 0; c < count; c++ {
			check = (check*31 + maxProfit(prices[c], profits[c]) + round) % 1000000007
		}
	}
	fmt.Printf("%d cases of %d items, %d rounds: checksum %d\n", count, n, rounds, check)
}
