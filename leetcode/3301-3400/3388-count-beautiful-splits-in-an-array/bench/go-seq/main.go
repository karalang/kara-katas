// LeetCode #3388 bench -- mirrors splits.kara: both conditions read from
// Z-arrays, one for the whole array and one for each suffix nums[i..].
package main

import "fmt"

func zArray(s []int64) []int {
	n := len(s)
	z := make([]int, n)
	if n == 0 {
		return z
	}
	z[0] = n
	left, right := 0, 0
	for k := 1; k < n; k++ {
		if k < right {
			z[k] = min(right-k, z[k-left])
		}
		for k+z[k] < n && s[z[k]] == s[k+z[k]] {
			z[k]++
		}
		if k+z[k] > right {
			left = k
			right = k + z[k]
		}
	}
	return z
}

func beautifulSplits(nums []int64) int64 {
	n := len(nums)
	whole := zArray(nums)
	var count int64
	for i := 1; i < n; i++ {
		rest := zArray(nums[i:])
		for j := i + 1; j < n; j++ {
			length := j - i
			if (length >= i && whole[i] >= i) || (n-j >= length && rest[length] >= length) {
				count++
			}
		}
	}
	return count
}

// ---- the bench --------------------------------------------------------

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	// 5000 values, the constraints' most, from 0 to 2, drawn once; then
	// 2 rounds, the r-th setting one value anew and counting again
	seed := int64(3388)
	n := 5000
	nums := make([]int64, n)
	for k := range nums {
		nums[k] = nextRandom(&seed) % 3
	}
	var total, check int64
	for r := 0; r < 2; r++ {
		nums[r*7919%n] = nextRandom(&seed) % 3
		got := beautifulSplits(nums)
		total += got
		check = (check*31 + got) % 1000000007
	}
	fmt.Printf("2 rounds over 5000 values: sum %d, checksum %d\n", total, check)
}
