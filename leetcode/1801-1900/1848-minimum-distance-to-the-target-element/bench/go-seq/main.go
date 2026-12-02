// LeetCode #1848: Minimum Distance to the Target Element -- the bench in
// Go: the ★ arm over 2 * 10^6 calls on one list of 1000 numbers from 1 to
// 100, built once, each call's target and start drawn from the checksum so
// far. Each call is handed a slice of the list, not a copy.
package main

import "fmt"

func getMinDistance(nums []int64, target, start int64) int64 {
	n := int64(len(nums))
	d := int64(0)
	for {
		if start-d >= 0 && nums[start-d] == target {
			return d
		}
		if start+d < n && nums[start+d] == target {
			return d
		}
		d++
	}
}

var seed int64 = 1848

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	nums := make([]int64, 1000)
	for i := range nums {
		nums[i] = 1 + nextRandom()%100
	}
	check := int64(0)
	for call := int64(0); call < 2000000; call++ {
		target := nums[(check*7+call)%1000]
		start := (check + call*13) % 1000
		check = (check*31 + getMinDistance(nums, target, start)) % 1000000007
	}
	fmt.Printf("2000000 calls: checksum %d\n", check)
}
