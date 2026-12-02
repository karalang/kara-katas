// LeetCode #3134 -- the ★ arm in Go: binary search on the median, each
// step a sliding window over a map of counts.
package main

import "fmt"

func atMost(nums []int64, k int) int64 {
	counts := map[int64]int64{}
	count := int64(0)
	start := 0
	for end, v := range nums {
		counts[v]++
		for len(counts) > k {
			gone := nums[start]
			counts[gone]--
			if counts[gone] == 0 {
				delete(counts, gone)
			}
			start++
		}
		count += int64(end - start + 1)
	}
	return count
}

func medianOfUniquenessArray(nums []int64) int64 {
	n := int64(len(nums))
	place := (n*(n+1)/2 - 1) / 2
	low, high := int64(1), n
	for low < high {
		mid := (low + high) / 2
		if atMost(nums, int(mid)) > place {
			high = mid
		} else {
			low = mid + 1
		}
	}
	return low
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	tops := []int64{10, 30, 100, 300, 1000, 3000, 10000, 30000, 100000, 100000}
	n := 100000
	seed := int64(3134)
	arrays := make([][]int64, 0, len(tops))
	for _, top := range tops {
		nums := make([]int64, n)
		for i := range nums {
			a := nextRandom(&seed)
			b := nextRandom(&seed)
			nums[i] = 1 + (a*32768+b)%top
		}
		arrays = append(arrays, nums)
	}
	check := int64(0)
	for _, nums := range arrays {
		check = (check*31 + medianOfUniquenessArray(nums)) % 1000000007
	}
	fmt.Printf("10 arrays of %d values: checksum %d\n", n, check)
}
