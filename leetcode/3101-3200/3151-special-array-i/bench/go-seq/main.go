// LeetCode #3151 -- the ★ arm in Go: each value against the one before
// it, returning false at the first pair of the same parity.
package main

import "fmt"

func isArraySpecial(nums []int64) bool {
	for i := 1; i < len(nums); i++ {
		if nums[i]%2 == nums[i-1]%2 {
			return false
		}
	}
	return true
}

var seed int64 = 3151

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	arrays := [][]int64{}
	for a := 0; a < 10000; a++ {
		start := nextRandom() % 2
		nums := make([]int64, 100)
		for i := range nums {
			nums[i] = 2*(nextRandom()%50) + 1 - (start+int64(i))%2
		}
		if nextRandom()%4 == 0 {
			nums[99] = nums[98]
		}
		arrays = append(arrays, nums)
	}
	special := int64(0)
	check := int64(0)
	for r := 0; r < 90; r++ {
		for c, nums := range arrays {
			if isArraySpecial(nums) {
				special++
				check = (check*31 + int64(c)) % 1000000007
			}
		}
	}
	fmt.Printf("10000 arrays of 100 values, 90 rounds: %d special, checksum %d\n", special, check)
}
