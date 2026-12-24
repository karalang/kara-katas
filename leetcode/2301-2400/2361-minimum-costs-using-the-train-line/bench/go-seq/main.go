// LeetCode #2361 bench -- Go: the star arm (two-state DP) on
// 20000 random cases from the LCG: length 1..100, segment costs
// and boarding fee 1..100. Every answer is folded into the
// checksum, so the whole output slice is forced.
package main

import "fmt"

func minimumCosts(regular []int64, express []int64, expressCost int64) []int64 {
	var reg int64
	exp := int64(1) << 60
	var costs []int64
	for i := range regular {
		nextReg := min(reg, exp) + regular[i]
		nextExp := min(reg+expressCost, exp) + express[i]
		reg = nextReg
		exp = nextExp
		costs = append(costs, min(reg, exp))
	}
	return costs
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 2361
	var check int64
	for c := 0; c < 20000; c++ {
		n := 1 + nextRandom(&seed)%100
		fee := 1 + nextRandom(&seed)%100
		var regular []int64
		var express []int64
		for i := int64(0); i < n; i++ {
			regular = append(regular, 1+nextRandom(&seed)%100)
			express = append(express, 1+nextRandom(&seed)%100)
		}
		for _, got := range minimumCosts(regular, express, fee) {
			check = (check*131 + got) % 1000000007
		}
	}
	fmt.Printf("20000 random cases: checksum %d\n", check)
}
