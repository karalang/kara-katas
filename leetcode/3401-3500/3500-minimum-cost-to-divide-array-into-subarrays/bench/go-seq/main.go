// LeetCode #3500 bench -- Go: the star arm
// (regrouped DP as a monotone convex hull trick,
// O(n) per case) on 2000 random cases of length
// 1000 (the constraint maximum) with k, nums and
// cost values in 1..=1000 from the LCG (seed
// 3500; k drawn first, then nums, then cost).
// Generation is inside the timed region. The
// checksum folds in each answer.
package main

import (
	"fmt"
	"math/big"
)

type line struct{ m, b int64 }

func evalLine(l line, x int64) int64 { return l.m*x + l.b }

// Cross-multiplied intersection comparison; the
// products overflow int64 at the constraint
// maxima, so they are done with big.Int.
func redundant(l1, l2, l3 line) bool {
	left := new(big.Int).Mul(
		big.NewInt(l2.b-l1.b), big.NewInt(l2.m-l3.m))
	right := new(big.Int).Mul(
		big.NewInt(l3.b-l2.b), big.NewInt(l1.m-l2.m))
	return left.Cmp(right) >= 0
}

func minimumCost(nums, cost []int64, k int64) int64 {
	n := len(nums)
	pref := make([]int64, n+1)
	for i := 0; i < n; i++ {
		pref[i+1] = pref[i] + nums[i]
	}
	suffix := make([]int64, n+1)
	for i := n - 1; i >= 0; i-- {
		suffix[i] = suffix[i+1] + cost[i]
	}
	hull := make([]line, 0, n)
	head := 0
	var dp int64
	for j := 1; j <= n; j++ {
		i := j - 1
		ln := line{suffix[i], dp + (k-pref[i])*suffix[i]}
		for len(hull)-head >= 2 &&
			redundant(hull[len(hull)-2], hull[len(hull)-1], ln) {
			hull = hull[:len(hull)-1]
		}
		hull = append(hull, ln)
		for len(hull)-head >= 2 &&
			evalLine(hull[head], pref[j]) >= evalLine(hull[head+1], pref[j]) {
			head++
		}
		dp = evalLine(hull[head], pref[j])
	}
	return dp
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3500
	var check int64
	for c := 0; c < 2000; c++ {
		k := 1 + nextRandom(&seed)%1000
		nums := make([]int64, 1000)
		for i := range nums {
			nums[i] = 1 + nextRandom(&seed)%1000
		}
		cost := make([]int64, 1000)
		for i := range cost {
			cost[i] = 1 + nextRandom(&seed)%1000
		}
		check = (check*131 + minimumCost(nums, cost, k)) % 1000000007
	}
	fmt.Printf("2000 random cases: checksum %d\n", check)
}
