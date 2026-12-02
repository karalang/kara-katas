// Mirror of good.kara's bench (the ★ arm).
package main

import "fmt"

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func maxI(a, b int64) int64 {
	if a > b {
		return a
	}
	return b
}

func maximumLength(nums []int64, k int) int64 {
	n := len(nums)
	longest := make([][]int64, n)
	for i := range longest {
		longest[i] = make([]int64, k+1)
		for c := range longest[i] {
			longest[i][c] = 1
		}
	}
	best := int64(0)
	for i := 0; i < n; i++ {
		for c := 0; c <= k; c++ {
			for p := 0; p < i; p++ {
				if nums[p] == nums[i] {
					longest[i][c] = maxI(longest[i][c], longest[p][c]+1)
				} else if c > 0 {
					longest[i][c] = maxI(longest[i][c], longest[p][c-1]+1)
				}
			}
		}
		best = maxI(best, longest[i][k])
	}
	return best
}

func main() {
	seed := int64(3176)
	arrays := make([][]int64, 0, 12)
	for t := int64(0); t < 12; t++ {
		spread := 2 + 5*t
		nums := make([]int64, 500)
		for i := range nums {
			nums[i] = nextRandom(&seed) % spread
		}
		arrays = append(arrays, nums)
	}
	total := int64(0)
	check := int64(0)
	for _, nums := range arrays {
		best := maximumLength(nums, 25)
		total += best
		check = (check*31 + best) % 1000000007
	}
	fmt.Printf("12 arrays of 500 values, k = 25: length sum %d, checksum %d\n", total, check)
}
