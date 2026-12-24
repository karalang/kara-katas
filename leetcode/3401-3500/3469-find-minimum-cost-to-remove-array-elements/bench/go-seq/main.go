// LeetCode #3469 bench -- Go: the star arm
// (bottom-up DP over the (first, i) state with two
// rolling rows) on 40 random arrays of n = 1000 from
// the LCG, values in 1..1000000 -- n at the constraint
// maximum, so each case runs about n^2/4 DP states.
// The checksum folds in each answer.
package main

import "fmt"

func llmax(a, b int64) int64 {
	if a > b {
		return a
	}
	return b
}

func llmin(a, b int64) int64 {
	if a < b {
		return a
	}
	return b
}

func minCost(nums []int64) int64 {
	n := len(nums)
	if n <= 2 {
		var best int64
		for _, x := range nums {
			best = llmax(best, x)
		}
		return best
	}
	dpNext := make([]int64, n)
	var top int
	if n%2 == 1 {
		for first := 0; first < n; first++ {
			dpNext[first] = nums[first]
		}
		top = n - 2
	} else {
		for first := 0; first < n-1; first++ {
			dpNext[first] = llmax(nums[first], nums[n-1])
		}
		top = n - 3
	}
	for i := top; i >= 1; i -= 2 {
		dpCur := make([]int64, n)
		for first := 0; first < i; first++ {
			a := nums[first]
			b := nums[i]
			c := nums[i+1]
			cand1 := llmax(a, b) + dpNext[i+1]
			cand2 := llmax(a, c) + dpNext[i]
			cand3 := llmax(b, c) + dpNext[first]
			dpCur[first] = llmin(cand1, llmin(cand2, cand3))
		}
		dpNext = dpCur
	}
	return dpNext[0]
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3469
	var check int64
	for c := 0; c < 40; c++ {
		nums := make([]int64, 0, 1000)
		for i := 0; i < 1000; i++ {
			nums = append(nums, 1+nextRandom(&seed)%1000000)
		}
		check = (check*131 + minCost(nums)) % 1000000007
	}
	fmt.Printf("40 random cases: checksum %d\n", check)
}
