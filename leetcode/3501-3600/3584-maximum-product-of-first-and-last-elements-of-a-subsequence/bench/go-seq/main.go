// Bench for LeetCode #3584: the star arm on 20
// cases of n = 100000 (the constraint ceiling),
// generated in the loop from the LCG (seed
// 3584, continuing across cases): each value is
// draw % 2001 - 1000, so values lie in
// -1000..1000 with both signs dense, and m
// spreads deterministically over the cases as
// 2 + (case * 4999) % 99999, so the eligible-
// prefix boundary lands at a different depth
// each case. Generation is inside the timed
// region for every implementation. Answers can
// be negative, so the sink folds every answer
// as check = (check * 131 + ((got % 1000000007)
// + 1000000007) % 1000000007) % 1000000007 and
// prints "20 cases: checksum N".

package main

import "fmt"

func maximumProduct(nums []int64, m int64) int64 {
	if m == 1 {
		var ans int64
		for _, x := range nums {
			if x*x > ans {
				ans = x * x
			}
		}
		return ans
	}
	n := int64(len(nums))
	preMin := nums[0]
	preMax := nums[0]
	ans := int64(-1) << 62
	for j := m - 1; j < n; j++ {
		if j > m-1 {
			x := nums[j-m+1]
			if x < preMin {
				preMin = x
			}
			if x > preMax {
				preMax = x
			}
		}
		var cand int64
		if nums[j] >= 0 {
			cand = preMax * nums[j]
		} else {
			cand = preMin * nums[j]
		}
		if cand > ans {
			ans = cand
		}
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3584
	var check int64
	for c := int64(0); c < 20; c++ {
		m := 2 + (c*4999)%99999
		nums := make([]int64, 0, 100000)
		for i := 0; i < 100000; i++ {
			nums = append(nums, nextRandom(&seed)%2001-1000)
		}
		got := maximumProduct(nums, m)
		check = (check*131 +
			((got%1000000007)+1000000007)%1000000007) %
			1000000007
	}
	fmt.Printf("20 cases: checksum %d\n", check)
}
