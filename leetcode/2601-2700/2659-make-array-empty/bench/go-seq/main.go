// LeetCode #2659: Make Array Empty -- the ★ arm in Go, benched: the places
// sorted by their numbers, a trip round the array counted for every step
// backwards, and the same workload as empty.kara.
package main

import (
	"fmt"
	"sort"
)

var seed int64 = 2659

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func place(n int64) int64 {
	a := nextRandom()
	b := nextRandom()
	return (a*32768 + b) % n
}

func countOperationsToEmptyArray(nums []int64) int64 {
	n := int64(len(nums))
	order := make([]int64, n)
	for i := range order {
		order[i] = int64(i)
	}
	sort.Slice(order, func(x, y int) bool { return nums[order[x]] < nums[order[y]] })
	ops := n
	for i := int64(1); i < n; i++ {
		if order[i] < order[i-1] {
			ops += n - i
		}
	}
	return ops
}

func main() {
	const n = 200000
	nums := make([]int64, n)
	for x := range nums {
		nums[x] = 7*int64(x) - 100000
	}
	for i := int64(n - 1); i >= 1; i-- {
		j := place(i + 1)
		nums[i], nums[j] = nums[j], nums[i]
	}
	var check int64
	for pass := int64(0); pass < 30; pass++ {
		for k := 0; k < 100; k++ {
			i := place(n)
			j := place(n)
			nums[i], nums[j] = nums[j], nums[i]
		}
		answer := countOperationsToEmptyArray(nums)
		check = (check*1009 + answer + pass) % 1000000007
	}
	fmt.Printf("30 passes over 200000 numbers: checksum %d\n", check)
}
