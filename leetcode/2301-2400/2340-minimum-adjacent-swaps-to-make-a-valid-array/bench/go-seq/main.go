// LeetCode #2340 bench -- Go: the star arm (one pass for the
// first minimum and last maximum, crossing saves one swap) on
// 20000 random cases from the LCG: length 1..100, values 1..100.
package main

import "fmt"

func minimumSwaps(nums []int64) int64 {
	if len(nums) == 0 {
		return 0
	}
	lo := nums[0]
	hi := nums[0]
	var firstMin int64
	var lastMax int64
	for i := 1; i < len(nums); i++ {
		if nums[i] < lo {
			lo = nums[i]
			firstMin = int64(i)
		}
		if nums[i] >= hi {
			hi = nums[i]
			lastMax = int64(i)
		}
	}
	ans := firstMin + (int64(len(nums)) - 1 - lastMax)
	if firstMin > lastMax {
		ans--
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 2340
	var check int64
	for c := 0; c < 20000; c++ {
		n := 1 + nextRandom(&seed)%100
		var nums []int64
		for i := int64(0); i < n; i++ {
			nums = append(nums, 1+nextRandom(&seed)%100)
		}
		got := minimumSwaps(nums)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("20000 random cases: checksum %d\n", check)
}
