// LeetCode #2681: Power of Heroes -- benchmark. The ★ arm's sum: the
// strengths sorted, and one pass carrying the sum of the weakest that
// each strength can end, doubled at each step. The same workload as
// power.kara.
package main

import (
	"fmt"
	"sort"
)

const MOD int64 = 1000000007

func sumOfPower(nums []int64) int64 {
	sorted := append([]int64(nil), nums...)
	sort.Slice(sorted, func(i, j int) bool { return sorted[i] < sorted[j] })
	var total, s int64
	for _, x := range sorted {
		total = (total + x*x%MOD*((x+s)%MOD)) % MOD
		s = (2*s + x) % MOD
	}
	return total
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func place(seed *int64, n int64) int64 {
	a := nextRandom(seed)
	b := nextRandom(seed)
	return (a*32768 + b) % n
}

func main() {
	var n int64 = 200000
	var seed int64 = 2681
	nums := make([]int64, n)
	for i := range nums {
		nums[i] = place(&seed, 1000000000) + 1
	}
	var check int64
	for pass := int64(0); pass < 40; pass++ {
		for j := 0; j < 1000; j++ {
			i := place(&seed, n)
			nums[i] = place(&seed, 1000000000) + 1
		}
		check = (check*1009 + sumOfPower(nums) + pass) % MOD
	}
	fmt.Printf("40 passes over 200000 strengths: checksum %d\n", check)
}
