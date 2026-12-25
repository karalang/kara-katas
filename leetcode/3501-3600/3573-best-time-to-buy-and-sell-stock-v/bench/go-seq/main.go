// LeetCode #3573 bench -- Go: the star
// arm (rolling dynamic programming over
// neutral/long/short rows indexed by
// completed transactions, each day's rows
// computed from the previous day's only)
// on 40 cases of n = 1000 prices with k =
// 250, generated in the loop from the LCG
// (seed 3573, continuing across cases):
// each price combines two draws as (hi *
// 32768 + lo) % 1000000000 + 1.
// Generation is inside the timed region
// for every implementation. The sink
// folds every answer as check = (check *
// 131 + got % 1000000007) % 1000000007,
// reducing got first because a profit can
// exceed the modulus. Rows are slices
// swapped by assignment. Untested: no Go
// toolchain.

package main

import "fmt"

const neg = -1000000000000000000

func maximumProfit(prices []int64, k int64) int64 {
	neutral := make([]int64, k+1)
	longPos := make([]int64, k+1)
	shortPos := make([]int64, k+1)
	nextNeutral := make([]int64, k+1)
	nextLong := make([]int64, k+1)
	nextShort := make([]int64, k+1)
	for t := int64(0); t <= k; t++ {
		neutral[t] = neg
		longPos[t] = neg
		shortPos[t] = neg
	}
	neutral[0] = 0
	for _, p := range prices {
		for t := int64(0); t <= k; t++ {
			best := neutral[t]
			if t > 0 {
				best = max(best, longPos[t-1]+p)
				best = max(best, shortPos[t-1]-p)
			}
			nextNeutral[t] = best
			if t < k {
				nextLong[t] = max(longPos[t],
					neutral[t]-p)
				nextShort[t] = max(shortPos[t],
					neutral[t]+p)
			} else {
				nextLong[t] = neg
				nextShort[t] = neg
			}
		}
		neutral, nextNeutral = nextNeutral, neutral
		longPos, nextLong = nextLong, longPos
		shortPos, nextShort = nextShort, shortPos
	}
	ans := int64(0)
	for t := int64(0); t <= k; t++ {
		ans = max(ans, neutral[t])
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	seed := int64(3573)
	check := int64(0)
	for c := 0; c < 40; c++ {
		prices := make([]int64, 0, 1000)
		for i := 0; i < 1000; i++ {
			hi := nextRandom(&seed)
			lo := nextRandom(&seed)
			prices = append(prices,
				(hi*32768+lo)%1000000000+1)
		}
		got := maximumProfit(prices, 250)
		check = (check*131 + got%1000000007) % 1000000007
	}
	fmt.Printf("40 cases: checksum %d\n", check)
}
