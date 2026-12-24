// LeetCode #1966 bench -- Go: the star arm (prefix-max and
// suffix-min arrays) on 100 rounds of 50000-element block-shuffled
// permutations from the LCG: blocks of 16 consecutive values, each
// block Fisher-Yates shuffled within itself, so the value ranges
// increase block by block. A purely shuffled permutation of this
// size almost always has no searchable number at all (the expected
// count is about 2 / n), so the block structure is what keeps the
// per-round count substantial and varying.
package main

import "fmt"

func binarySearchableNumbers(nums []int64) int64 {
	n := len(nums)
	if n == 0 {
		return 0
	}
	prefixMax := make([]int64, n)
	suffixMin := make([]int64, n)
	for i := 0; i < n; i++ {
		if i == 0 || nums[i] > prefixMax[i-1] {
			prefixMax[i] = nums[i]
		} else {
			prefixMax[i] = prefixMax[i-1]
		}
	}
	for i := n - 1; i >= 0; i-- {
		if i == n-1 || nums[i] < suffixMin[i+1] {
			suffixMin[i] = nums[i]
		} else {
			suffixMin[i] = suffixMin[i+1]
		}
	}
	var count int64
	for i := 0; i < n; i++ {
		if prefixMax[i] == nums[i] && suffixMin[i] == nums[i] {
			count++
		}
	}
	return count
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func benchCase(seed *int64, n int64) []int64 {
	a := make([]int64, n)
	for i := int64(0); i < n; i++ {
		a[i] = i - n/2
	}
	for start := int64(0); start < n; start += 16 {
		end := start + 16
		if end > n {
			end = n
		}
		for i := end - 1; i > start; i-- {
			j := start + nextRandom(seed)%(i-start+1)
			a[i], a[j] = a[j], a[i]
		}
	}
	return a
}

func main() {
	var seed int64 = 1966
	var check int64
	for round := 0; round < 100; round++ {
		got := binarySearchableNumbers(benchCase(&seed, 50000))
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("100 rounds of 50000 block-shuffled: checksum %d\n", check)
}
