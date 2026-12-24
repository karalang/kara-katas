// LeetCode #3542 bench -- Go: the star arm
// (one pass with a monotonic increasing
// stack) on 4000 arrays of length 2000
// generated in the loop from the LCG (seed
// 3542): each step advances seed = (seed *
// 1103515245 + 12345) % 2147483648 and takes
// the value seed % 100001, covering the full
// constraint range 0..=100000. Generation is
// inside the timed region. The checksum
// folds in every answer as check = (check *
// 131 + got) % 1000000007.
package main

import "fmt"

func minOperations(nums []int64) int64 {
	var stack []int64
	var ops int64
	for _, x := range nums {
		if x == 0 {
			stack = stack[:0]
			continue
		}
		for len(stack) > 0 && stack[len(stack)-1] > x {
			stack = stack[:len(stack)-1]
		}
		if len(stack) == 0 || stack[len(stack)-1] < x {
			stack = append(stack, x)
			ops++
		}
	}
	return ops
}

func main() {
	var seed int64 = 3542
	var check int64
	for c := 0; c < 4000; c++ {
		nums := make([]int64, 0, 2000)
		for i := 0; i < 2000; i++ {
			seed = (seed*1103515245 + 12345) % 2147483648
			nums = append(nums, seed%100001)
		}
		check = (check*131 + minOperations(nums)) % 1000000007
	}
	fmt.Printf("4000 random cases: checksum %d\n", check)
}
