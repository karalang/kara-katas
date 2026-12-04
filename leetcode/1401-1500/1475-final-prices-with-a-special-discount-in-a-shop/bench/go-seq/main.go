// LeetCode #1475: Final Prices With a Special Discount in a Shop -- bench,
// Go mirror of final_prices.kara
package main

import "fmt"

func finalPrices(prices []int32) []int32 {
	paid := append([]int32(nil), prices...)
	var waiting []int
	for j, p := range prices {
		for len(waiting) > 0 {
			i := waiting[len(waiting)-1]
			if prices[i] < p {
				break
			}
			paid[i] -= p
			waiting = waiting[:len(waiting)-1]
		}
		waiting = append(waiting, j)
	}
	return paid
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	seed := int64(1475)
	shops := make([][]int32, 1000)
	for s := range shops {
		shops[s] = make([]int32, 500)
		for j := range shops[s] {
			shops[s][j] = int32(1 + nextRandom(&seed)%1000)
		}
	}
	check := int64(0)
	for pass := int64(0); pass < 40; pass++ {
		for s := 0; s < 1000; s++ {
			shops[s][check%500] = int32(1 + (check/7)%1000)
			paid := finalPrices(shops[s])
			sum := int64(0)
			for j, x := range paid {
				sum += int64(x) * int64(j+1)
			}
			check = (check*31 + sum + pass) % 1000000007
		}
	}
	fmt.Printf("40 passes over 1000 shops of 500 prices: checksum %d\n", check)
}
