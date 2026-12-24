// LeetCode #2431 bench -- Go: the star arm (in-place
// budget-by-coupons knapsack) on 100 random cases from the
// LCG: 40 fruits each, price and tastiness 1..30, budget 150,
// 5 coupons.
package main

import "fmt"

func maxTastiness(price []int64, tastiness []int64, maxAmount int64, maxCoupons int64) int64 {
	width := maxCoupons + 1
	dp := make([]int64, (maxAmount+1)*width)
	for i := range price {
		p := price[i]
		half := p / 2
		t := tastiness[i]
		for a := maxAmount; a >= half; a-- {
			for c := maxCoupons; c >= 0; c-- {
				best := dp[a*width+c]
				if a >= p && t+dp[(a-p)*width+c] > best {
					best = t + dp[(a-p)*width+c]
				}
				if c > 0 && t+dp[(a-half)*width+c-1] > best {
					best = t + dp[(a-half)*width+c-1]
				}
				dp[a*width+c] = best
			}
		}
	}
	return dp[maxAmount*width+maxCoupons]
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 2431
	var check int64
	for cs := 0; cs < 100; cs++ {
		var price []int64
		var tastiness []int64
		for i := 0; i < 40; i++ {
			price = append(price, 1+nextRandom(&seed)%30)
			tastiness = append(tastiness, 1+nextRandom(&seed)%30)
		}
		got := maxTastiness(price, tastiness, 150, 5)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("100 random cases: checksum %d\n", check)
}
