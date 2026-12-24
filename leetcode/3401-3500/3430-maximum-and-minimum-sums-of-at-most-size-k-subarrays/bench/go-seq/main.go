// LeetCode #3430 bench -- Go: the star arm
// (monotonic-stack contribution counting with the
// length cap counted by inclusion-exclusion) on 12
// arrays from the LCG, each 50000 values in
// -1000..1000 with k = 1000. The checksum folds in
// each answer (Euclidean remainder, since answers
// can be negative). Generation is inside the timed
// region.
package main

import "fmt"

func tri(t int64) int64 {
	if t < 0 {
		return 0
	}
	return (t + 1) * (t + 2) / 2
}

func countPairs(left, right, k int64) int64 {
	cap := k - 1
	return tri(cap) - tri(cap-left) - tri(cap-right) + tri(cap-left-right)
}

func contribution(nums []int64, k int64, isMin bool) int64 {
	n := len(nums)
	prevBound := make([]int64, n)
	nextBound := make([]int64, n)
	stack := make([]int, 0, n)
	for i := 0; i < n; i++ {
		for len(stack) > 0 {
			top := stack[len(stack)-1]
			pop := nums[top] <= nums[i]
			if isMin {
				pop = nums[top] >= nums[i]
			}
			if !pop {
				break
			}
			stack = stack[:len(stack)-1]
		}
		prevBound[i] = -1
		if len(stack) > 0 {
			prevBound[i] = int64(stack[len(stack)-1])
		}
		stack = append(stack, i)
	}
	stack = stack[:0]
	for i := n - 1; i >= 0; i-- {
		for len(stack) > 0 {
			top := stack[len(stack)-1]
			pop := nums[top] < nums[i]
			if isMin {
				pop = nums[top] > nums[i]
			}
			if !pop {
				break
			}
			stack = stack[:len(stack)-1]
		}
		nextBound[i] = int64(n)
		if len(stack) > 0 {
			nextBound[i] = int64(stack[len(stack)-1])
		}
		stack = append(stack, i)
	}
	var ans int64
	for i := 0; i < n; i++ {
		ans += nums[i] * countPairs(int64(i)-prevBound[i], nextBound[i]-int64(i), k)
	}
	return ans
}

func minMaxSubarraySum(nums []int64, k int64) int64 {
	if k <= 0 || len(nums) == 0 {
		return 0
	}
	kk := k
	if int64(len(nums)) < kk {
		kk = int64(len(nums))
	}
	return contribution(nums, kk, true) + contribution(nums, kk, false)
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3430
	var check int64
	for q := 0; q < 12; q++ {
		nums := make([]int64, 0, 50000)
		for v := 0; v < 50000; v++ {
			nums = append(nums, nextRandom(&seed)%2001-1000)
		}
		got := minMaxSubarraySum(nums, 1000)
		check = (check*131 + got) % 1000000007
		if check < 0 {
			check += 1000000007
		}
	}
	fmt.Printf("12 queries: checksum %d\n", check)
}
