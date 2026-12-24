// LeetCode #2422 bench -- Go: the star arm (two pointers
// carrying segment sums) on 2000 random cases from the LCG:
// 1..1000 elements each, values 1..32768 (the LCG output
// range, capped at 10^6).
package main

import "fmt"

func minimumOperations(nums []int64) int64 {
	n := len(nums)
	if n == 0 {
		return 0
	}
	i, j := 0, n-1
	left, right := nums[i], nums[j]
	var ops int64
	for i < j {
		if left == right {
			i++
			j--
			if i <= j {
				left, right = nums[i], nums[j]
			}
		} else if left < right {
			i++
			left += nums[i]
			ops++
		} else {
			j--
			right += nums[j]
			ops++
		}
	}
	return ops
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 2422
	var check int64
	for c := 0; c < 2000; c++ {
		n := 1 + nextRandom(&seed)%1000
		var nums []int64
		for i := int64(0); i < n; i++ {
			nums = append(nums, 1+nextRandom(&seed)%1000000)
		}
		got := minimumOperations(nums)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("2000 random cases: checksum %d\n", check)
}
