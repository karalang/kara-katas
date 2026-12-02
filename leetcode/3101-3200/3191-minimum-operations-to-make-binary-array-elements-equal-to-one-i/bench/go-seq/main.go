// Mirror of operations.kara (the ★ arm) and its bench.
package main

import "fmt"

func minOperations(given []int64) int64 {
	nums := append([]int64(nil), given...)
	n := len(nums)
	var operations int64
	for i := 0; i < n-2; i++ {
		if nums[i] == 0 {
			for k := i; k < i+3; k++ {
				nums[k] ^= 1
			}
			operations++
		}
	}
	if nums[n-2] == 1 && nums[n-1] == 1 {
		return operations
	}
	return -1
}

var seed int64 = 3191

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	var arrays [][]int64
	for t := 0; t < 8; t++ {
		nums := make([]int64, 100000)
		for i := range nums {
			nums[i] = 1
		}
		for f := 0; f < 10000*(t+1); f++ {
			r := nextRandom() * 32768
			at := (r + nextRandom()) % 99998
			for k := at; k < at+3; k++ {
				nums[k] = 1 - nums[k]
			}
		}
		arrays = append(arrays, nums)
	}
	var total, check int64
	for round := 0; round < 80; round++ {
		for _, nums := range arrays {
			operations := minOperations(nums)
			total += operations
			check = (check*31 + operations + 1) % 1000000007
		}
	}
	fmt.Printf("8 arrays of 100000 bits, 80 rounds: operations sum %d, checksum %d\n", total, check)
}
