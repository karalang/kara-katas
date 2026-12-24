// LeetCode #3452 bench -- Go: the star arm (mark the losers of
// each distance-k pair in one pass over the shifted views --
// nums[i] against nums[i+k] for i in 0..n-k -- then sum the
// unmarked) on 2000 random arrays from the LCG: 8000..12000
// values in 0..999, k in 1..floor(n / 2). The checksum folds in
// each case's answer.
package main

import "fmt"

func sumOfGoodNumbers(nums []int64, k int64) int64 {
	n := int64(len(nums))
	if k >= n {
		var total int64
		for _, v := range nums {
			total += v
		}
		return total
	}
	bad := make([]bool, n)
	for i := int64(0); i < n-k; i++ {
		a := nums[i]
		b := nums[i+k]
		if a <= b {
			bad[i] = true
		}
		if b <= a {
			bad[i+k] = true
		}
	}
	var total int64
	for i, v := range nums {
		if !bad[i] {
			total += v
		}
	}
	return total
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3452
	var check int64
	for c := 0; c < 2000; c++ {
		n := 8000 + nextRandom(&seed)%4001
		k := 1 + nextRandom(&seed)%(n/2)
		nums := make([]int64, 0, n)
		for v := int64(0); v < n; v++ {
			nums = append(nums, nextRandom(&seed)%1000)
		}
		check = (check*131 + sumOfGoodNumbers(nums, k)) % 1000000007
	}
	fmt.Printf("2000 random cases: checksum %d\n", check)
}
