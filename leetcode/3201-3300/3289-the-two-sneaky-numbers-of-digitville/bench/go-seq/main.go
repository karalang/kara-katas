// LeetCode #3289 -- the bench, in Go, the same as sneaky.kara: a count
// for every value from 0 to n - 1, taken in one pass; the two values
// counted twice are the answer, in rising order.
package main

import (
	"fmt"
	"sort"
)

func getSneakyNumbers(nums []int64) []int64 {
	n := len(nums) - 2
	count := make([]int64, n)
	for _, x := range nums {
		count[x]++
	}
	found := []int64{}
	for v := 0; v < n; v++ {
		if count[v] == 2 {
			found = append(found, int64(v))
		}
	}
	return found
}

var seed int64

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func sneakyOf(n int64) []int64 {
	nums := make([]int64, 0, n+2)
	for i := int64(0); i < n; i++ {
		nums = append(nums, i)
	}
	a := nextRandom() % n
	b := nextRandom() % n
	for b == a {
		b = nextRandom() % n
	}
	nums = append(nums, a, b)
	for i := int64(len(nums) - 1); i >= 1; i-- {
		j := nextRandom() % (i + 1)
		nums[i], nums[j] = nums[j], nums[i]
	}
	return nums
}

func main() {
	// 150000 arrays with n = 100, the constraints' most, all drawn
	// before any is answered
	seed = 3289
	arrays := make([][]int64, 0, 150000)
	for c := 0; c < 150000; c++ {
		arrays = append(arrays, sneakyOf(100))
	}
	var total, check int64
	for _, nums := range arrays {
		pair := getSneakyNumbers(nums)
		sort.Slice(pair, func(a, b int) bool { return pair[a] < pair[b] })
		total += pair[0] + pair[1]
		check = (check*31 + pair[0]*101 + pair[1]) % 1000000007
	}
	fmt.Printf("150000 arrays of 102 values: value sum %d, checksum %d\n", total, check)
}
