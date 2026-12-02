// LeetCode #2907: Maximum Profitable Triplets With Increasing Prices I --
// the bench's Go mirror (see ../triplets.kara).
package main

import "fmt"

var seed int64 = 2907

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func maxProfit(prices, profits []int64) int64 {
	n := len(prices)
	var best int64 = -1
	for j := 1; j < n-1; j++ {
		var left, right int64
		for i := 0; i < j; i++ {
			if prices[i] < prices[j] && profits[i] > left {
				left = profits[i]
			}
		}
		for k := j + 1; k < n; k++ {
			if prices[k] > prices[j] && profits[k] > right {
				right = profits[k]
			}
		}
		if left > 0 && right > 0 && left+profits[j]+right > best {
			best = left + profits[j] + right
		}
	}
	return best
}

func main() {
	const count, rounds, n = 16, 2, 2000
	type kase struct{ prices, profits []int64 }
	cases := make([]kase, 0, count)
	for c := 0; c < count; c++ {
		top := 1 + nextRandom()%1000000
		prices := make([]int64, n)
		for i := range prices {
			a := nextRandom()
			prices[i] = 1 + (a*32768+nextRandom())%top
		}
		profits := make([]int64, n)
		for i := range profits {
			a := nextRandom()
			profits[i] = 1 + (a*32768+nextRandom())%1000000
		}
		cases = append(cases, kase{prices, profits})
	}
	var total, check int64
	for round := int64(0); round < rounds; round++ {
		for _, k := range cases {
			best := maxProfit(k.prices, k.profits)
			total += best
			check = (check*31 + best + 1 + round) % 1000000007
		}
	}
	fmt.Printf("%d cases of %d, %d rounds: profits total %d, checksum %d\n", count, n, rounds, total, check)
}
