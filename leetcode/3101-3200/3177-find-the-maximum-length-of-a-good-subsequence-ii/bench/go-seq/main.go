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
	ending := map[int64][]int64{}
	overall := make([]int64, k+1)
	for _, x := range nums {
		mine := make([]int64, k+1)
		if row, ok := ending[x]; ok {
			copy(mine, row)
		}
		for c := k; c >= 0; c-- {
			mine[c]++
			if c > 0 {
				mine[c] = maxI(mine[c], overall[c-1]+1)
			}
			overall[c] = maxI(overall[c], mine[c])
		}
		ending[x] = mine
	}
	return overall[k]
}

func main() {
	seed := int64(3177)
	arrays := make([][]int64, 0, 100)
	for t := int64(0); t < 100; t++ {
		spread := 2 + 10*t
		nums := make([]int64, 5000)
		for i := range nums {
			r := nextRandom(&seed) * 32768
			r += nextRandom(&seed)
			nums[i] = r % spread
		}
		arrays = append(arrays, nums)
	}
	total := int64(0)
	check := int64(0)
	for _, nums := range arrays {
		best := maximumLength(nums, 50)
		total += best
		check = (check*31 + best) % 1000000007
	}
	fmt.Printf("100 arrays of 5000 values, k = 50: length sum %d, checksum %d\n", total, check)
}
