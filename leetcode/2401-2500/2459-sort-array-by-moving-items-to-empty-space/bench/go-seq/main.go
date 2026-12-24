// LeetCode #2459 bench -- Go: the star arm (cycle
// decomposition against both sorted targets) on 2000
// random cases from the LCG: permutations of 0..n-1 with
// n in 1..1000, Fisher-Yates from the back.
package main

import "fmt"

func targetCost(nums []int64, shift, blankTarget int64) int64 {
	n := int64(len(nums))
	visited := make([]bool, len(nums))
	var total int64
	for i := int64(0); i < n; i++ {
		if visited[i] || (nums[i]+shift)%n == i {
			visited[i] = true
			continue
		}
		var length int64
		containsBlank := false
		j := i
		for !visited[j] {
			visited[j] = true
			length++
			if j == blankTarget {
				containsBlank = true
			}
			j = (nums[j] + shift) % n
		}
		if containsBlank {
			total += length - 1
		} else {
			total += length + 1
		}
	}
	return total
}

func sortArray(nums []int64) int64 {
	n := int64(len(nums))
	if n <= 1 {
		return 0
	}
	front := targetCost(nums, 0, 0)
	back := targetCost(nums, n-1, n-1)
	if front < back {
		return front
	}
	return back
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 2459
	var check int64
	for c := 0; c < 2000; c++ {
		n := 1 + nextRandom(&seed)%1000
		nums := make([]int64, n)
		for i := int64(0); i < n; i++ {
			nums[i] = i
		}
		for i := n - 1; i > 0; i-- {
			j := nextRandom(&seed) % (i + 1)
			nums[i], nums[j] = nums[j], nums[i]
		}
		got := sortArray(nums)
		check = (check*131 + got) % 1000000007
	}
	fmt.Printf("2000 random cases: checksum %d\n", check)
}
