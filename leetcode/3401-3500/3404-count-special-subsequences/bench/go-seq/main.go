// LeetCode #3404 bench -- Go: the star arm (sweep r, map
// from reduced ratio nums[p] / nums[q] to left-pair
// counts, probe with nums[s] / nums[r]) on 10 random
// arrays from the LCG: length 1000, values in 1..10, so
// reduced ratios repeat constantly and most probes hit.
// The checksum folds in each answer. Generation is inside
// the timed region for every implementation.
package main

import "fmt"

func gcd(a int64, b int64) int64 {
	if b == 0 {
		return a
	}
	return gcd(b, a%b)
}

func reduced(a int64, b int64) [2]int64 {
	g := gcd(a, b)
	return [2]int64{a / g, b / g}
}

func numberOfSubsequences(nums []int64) int64 {
	n := len(nums)
	ratios := make(map[[2]int64]int64)
	var ans int64
	for r := 0; r < n; r++ {
		q := r - 2
		if q >= 2 {
			for p := 0; p < q-1; p++ {
				ratios[reduced(nums[p], nums[q])]++
			}
		}
		for s := r + 2; s < n; s++ {
			ans += ratios[reduced(nums[s], nums[r])]
		}
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3404
	var check int64
	for c := 0; c < 10; c++ {
		nums := make([]int64, 0, 1000)
		for i := 0; i < 1000; i++ {
			nums = append(nums, 1+nextRandom(&seed)%10)
		}
		check = (check*131 + numberOfSubsequences(nums)) % 1000000007
	}
	fmt.Printf("10 random cases: checksum %d\n", check)
}
