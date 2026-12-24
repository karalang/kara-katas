// LeetCode #2393 bench -- Go: the star arm (ending-run scan)
// on 2000 random cases from the LCG: 1..1000 elements each,
// values 1..32768 (the LCG output range, capped at 10^6).
package main

import "fmt"

func countSubarrays(nums []int64) int64 {
	var total int64
	var run int64
	var prev int64
	havePrev := false
	for _, x := range nums {
		if havePrev && x > prev {
			run++
		} else {
			run = 1
		}
		total += run
		prev = x
		havePrev = true
	}
	return total
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 2393
	var check int64
	for c := 0; c < 2000; c++ {
		n := 1 + nextRandom(&seed)%1000
		var nums []int64
		for i := int64(0); i < n; i++ {
			nums = append(nums, 1+nextRandom(&seed)%1000000)
		}
		got := countSubarrays(nums)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("2000 random cases: checksum %d\n", check)
}
