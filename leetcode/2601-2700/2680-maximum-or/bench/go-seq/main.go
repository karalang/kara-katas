// LeetCode #2680: Maximum OR -- benchmark. The ★ arm's answer: the ORs
// of the numbers after each place, then every place tried as the one
// doubled k times with the OR of those before it. The same workload as
// maximum_or.kara.
package main

import "fmt"

func maximumOr(nums []int64, k int64) int64 {
	n := len(nums)
	after := make([]int64, n+1)
	for i := n - 1; i >= 0; i-- {
		after[i] = after[i+1] | nums[i]
	}
	var before, best int64
	for i := 0; i < n; i++ {
		c := before | (nums[i] << k) | after[i+1]
		if c > best {
			best = c
		}
		before |= nums[i]
	}
	return best
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func place(seed *int64, n int64) int64 {
	a := nextRandom(seed)
	b := nextRandom(seed)
	return (a*32768 + b) % n
}

func main() {
	var n int64 = 200000
	var seed int64 = 2680
	nums := make([]int64, n)
	for i := range nums {
		nums[i] = place(&seed, 1048576) + 1
	}
	var check int64
	for pass := int64(0); pass < 500; pass++ {
		for j := 0; j < 1000; j++ {
			i := place(&seed, n)
			nums[i] = place(&seed, 1048576) + 1
		}
		k := pass%15 + 1
		check = (check*1009 + maximumOr(nums, k)%1000000007 + pass) % 1000000007
	}
	fmt.Printf("500 passes over 200000 numbers: checksum %d\n", check)
}
