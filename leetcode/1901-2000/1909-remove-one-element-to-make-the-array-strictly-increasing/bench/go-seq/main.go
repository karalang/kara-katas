// LeetCode #1909: Remove One Element to Make the Array Strictly Increasing --
// the bench in Go: the ★ arm over 1000000 calls, as can_be_increasing.kara.
package main

import "fmt"

func canBeIncreasing(nums []int64) bool {
	dropped := false
	last := nums[0]
	for i := 1; i < len(nums); i++ {
		if nums[i] > last {
			last = nums[i]
			continue
		}
		if dropped {
			return false
		}
		dropped = true
		if i < 2 || nums[i] > nums[i-2] {
			last = nums[i]
		}
	}
	return true
}

var seed int64 = 1909

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	lists := make([][]int64, 20)
	for k := range lists {
		nums := make([]int64, 1000)
		for i := range nums {
			nums[i] = int64(i + 1)
		}
		at := nextRandom() % 1000
		nums[at] = 1 + nextRandom()%1000
		lists[k] = nums
	}
	var check int64
	for i := int64(0); i < 1000000; i++ {
		k := (check + i) % 20
		v := int64(1)
		if canBeIncreasing(lists[k]) {
			v = 2
		}
		check = (check*31 + v) % 1000000007
	}
	fmt.Printf("1000000 calls: checksum %d\n", check)
}
