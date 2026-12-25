// Bench for LeetCode #3583: the star arm on 20
// cases of n = 100000 (the constraint ceiling),
// generated in the loop from the LCG (seed
// 3583, continuing across cases): each value is
// draw % 16, so values lie in 0..15 and doubled
// outer values occur constantly -- a small
// value range is what makes the count large and
// exercises the product-and-modulo step at
// nearly every middle. Generation is inside the
// timed region for every implementation. The
// sink folds every answer as check = (check *
// 131 + got % 1000000007) % 1000000007 and
// prints "20 cases: checksum N".

package main

import "fmt"

func specialTriplets(nums []int64) int64 {
	var mx int64
	for _, x := range nums {
		if x > mx {
			mx = x
		}
	}
	left := make([]int64, mx+1)
	right := make([]int64, mx+1)
	for _, x := range nums {
		right[x]++
	}
	var ans int64
	for _, x := range nums {
		right[x]--
		if 2*x <= mx {
			ans = (ans + left[2*x]*right[2*x]) % 1000000007
		}
		left[x]++
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3583
	var check int64
	for c := 0; c < 20; c++ {
		nums := make([]int64, 0, 100000)
		for i := 0; i < 100000; i++ {
			nums = append(nums, nextRandom(&seed)%16)
		}
		got := specialTriplets(nums)
		check = (check*131 + got%1000000007) % 1000000007
	}
	fmt.Printf("20 cases: checksum %d\n", check)
}
