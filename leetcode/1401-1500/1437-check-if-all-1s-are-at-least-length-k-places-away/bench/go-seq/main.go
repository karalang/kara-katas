// LeetCode #1437 bench -- Go: the star arm (last-one scan), same workload.
package main

import "fmt"

func kLengthApart(nums []int, k int) bool {
	last := -1
	for i, x := range nums {
		if x == 1 {
			if last >= 0 && i-last-1 < k {
				return false
			}
			last = i
		}
	}
	return true
}

func main() {
	seed := int64(1437)
	check := int64(0)
	for round := 0; round < 200; round++ {
		nums := make([]int, 100000)
		for i := range nums {
			seed = (seed*1103515245 + 12345) % 2147483648
			if i%100 == 0 {
				nums[i] = 1
			}
		}
		got := int64(0)
		if kLengthApart(nums, 99) {
			got = 1
		}
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("200 rounds of 100000 numbers: checksum %d\n", check)
}
