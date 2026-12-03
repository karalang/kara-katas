// Mirror of cost.kara (the ★ arm) and its bench.
package main

import (
	"fmt"
	"math"
)

func maximumTotalCost(nums []int64) int64 {
	added := nums[0]
	subtracted := int64(math.MinInt64)
	for _, x := range nums[1:] {
		nextAdded := max(added, subtracted) + x
		subtracted = added - x
		added = nextAdded
	}
	return max(added, subtracted)
}

var seed int64 = 3196

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	var arrays [][]int64
	for t := 0; t < 20; t++ {
		nums := make([]int64, 100000)
		for i := range nums {
			hi := nextRandom()
			lo := nextRandom()
			nums[i] = (hi*32768+lo)%2000000001 - 1000000000
		}
		arrays = append(arrays, nums)
	}
	var total, check int64
	for round := 0; round < 25; round++ {
		for _, nums := range arrays {
			cost := maximumTotalCost(nums)
			total += cost
			check = (check*31 + cost%1000000007 + 1000000007) % 1000000007
		}
	}
	fmt.Printf("20 arrays of 100000 values, 25 rounds: cost sum %d, checksum %d\n", total, check)
}
