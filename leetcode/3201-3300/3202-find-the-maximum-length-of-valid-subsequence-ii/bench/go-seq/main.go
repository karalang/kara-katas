// Mirror of valid.kara (the ★ arm) and its bench.
package main

import "fmt"

func maximumLength(nums []int64, k int64) int64 {
	best := make([][]int64, k)
	for i := range best {
		best[i] = make([]int64, k)
	}
	var longest int64
	for _, v := range nums {
		x := v % k
		for y := int64(0); y < k; y++ {
			best[y][x] = best[x][y] + 1
			longest = max(longest, best[y][x])
		}
	}
	return longest
}

var seed int64 = 3202

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	var arrays [][]int64
	for t := 0; t < 4; t++ {
		nums := make([]int64, 1000)
		for i := range nums {
			hi := nextRandom()
			lo := nextRandom()
			nums[i] = 1 + (hi*32768+lo)%10000000
		}
		arrays = append(arrays, nums)
	}
	var total, check int64
	for round := 0; round < 12; round++ {
		for _, nums := range arrays {
			length := maximumLength(nums, 1000)
			total += length
			check = (check*31 + length) % 1000000007
		}
	}
	fmt.Printf("4 arrays of 1000 values with k of 1000, 12 rounds: length sum %d, checksum %d\n", total, check)
}
