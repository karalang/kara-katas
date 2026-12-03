// Mirror of operations.kara (the ★ arm) and its bench. Each answer is
// given its own copy of the array, as the Kāra arm takes it `own`.
package main

import "fmt"

func minOperations(nums []int64) int64 {
	var operations int64
	for _, v := range nums {
		if v^(operations%2) == 0 {
			operations++
		}
	}
	return operations
}

var seed int64 = 3192

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	var arrays [][]int64
	for t := int64(0); t < 8; t++ {
		var nums []int64
		bit := nextRandom() % 2
		for i := 0; i < 100000; i++ {
			if nextRandom()%(t+2) == 0 {
				bit = 1 - bit
			}
			nums = append(nums, bit)
		}
		arrays = append(arrays, nums)
	}
	var total, check int64
	for round := 0; round < 130; round++ {
		for _, nums := range arrays {
			operations := minOperations(append([]int64(nil), nums...))
			total += operations
			check = (check*31 + operations) % 1000000007
		}
	}
	fmt.Printf("8 arrays of 100000 bits, 130 rounds: operations sum %d, checksum %d\n", total, check)
}
