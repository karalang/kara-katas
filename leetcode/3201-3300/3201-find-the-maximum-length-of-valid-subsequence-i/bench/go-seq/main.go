// Mirror of valid.kara (the ★ arm) and its bench.
package main

import "fmt"

func maximumLength(nums []int64) int64 {
	var evens int64
	for _, v := range nums {
		if v%2 == 0 {
			evens++
		}
	}
	odds := int64(len(nums)) - evens
	alternating := int64(1)
	for i := 1; i < len(nums); i++ {
		if nums[i]%2 != nums[i-1]%2 {
			alternating++
		}
	}
	return max(evens, odds, alternating)
}

var seed int64 = 3201

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	var arrays [][]int64
	for t := 0; t < 20; t++ {
		nums := make([]int64, 200000)
		for i := range nums {
			hi := nextRandom()
			lo := nextRandom()
			nums[i] = 1 + (hi*32768+lo)%10000000
		}
		arrays = append(arrays, nums)
	}
	var total, check int64
	for round := 0; round < 5; round++ {
		for _, nums := range arrays {
			length := maximumLength(nums)
			total += length
			check = (check*31 + length) % 1000000007
		}
	}
	fmt.Printf("20 arrays of 200000 values, 5 rounds: length sum %d, checksum %d\n", total, check)
}
