// LeetCode #3432 bench -- Go: the star arm (total
// parity; the sum is a range loop) on 200 arrays
// from the LCG, each 25000 values in 1..100. The
// checksum folds in each answer. Generation is
// inside the timed region.
package main

import "fmt"

func countPartitions(nums []int64) int64 {
	n := int64(len(nums))
	if n < 2 {
		return 0
	}
	var total int64
	for _, x := range nums {
		total += x
	}
	if total%2 == 0 {
		return n - 1
	}
	return 0
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3432
	var check int64
	for q := 0; q < 200; q++ {
		nums := make([]int64, 0, 25000)
		for i := 0; i < 25000; i++ {
			nums = append(nums, 1+nextRandom(&seed)%100)
		}
		got := countPartitions(nums)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("200 queries: checksum %d\n", check)
}
