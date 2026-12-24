// LeetCode #1950 bench -- Go: the star arm (monotonic-stack spans
// plus suffix maximum) on 100 rounds of 50000-number arrays from the
// LCG, values below 1000000, each round's answer folded element by
// element into the checksum.
package main

import "fmt"

func findMaximums(nums []int64) []int64 {
	n := int64(len(nums))
	prev := make([]int64, n)
	for i := range prev {
		prev[i] = -1
	}
	var stack []int64
	for i := int64(0); i < n; i++ {
		for len(stack) > 0 && nums[stack[len(stack)-1]] >= nums[i] {
			stack = stack[:len(stack)-1]
		}
		if len(stack) > 0 {
			prev[i] = stack[len(stack)-1]
		}
		stack = append(stack, i)
	}
	ans := make([]int64, n)
	for i := range ans {
		ans[i] = -1 << 63
	}
	stack = stack[:0]
	for i := n - 1; i >= 0; i-- {
		for len(stack) > 0 && nums[stack[len(stack)-1]] > nums[i] {
			stack = stack[:len(stack)-1]
		}
		next := n
		if len(stack) > 0 {
			next = stack[len(stack)-1]
		}
		span := next - prev[i] - 1
		if nums[i] > ans[span-1] {
			ans[span-1] = nums[i]
		}
		stack = append(stack, i)
	}
	for i := n - 2; i >= 0; i-- {
		if ans[i+1] > ans[i] {
			ans[i] = ans[i+1]
		}
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 1950
	var check int64
	for round := 0; round < 100; round++ {
		nums := make([]int64, 50000)
		for i := range nums {
			nums[i] = nextRandom(&seed) % 1000000
		}
		for _, x := range findMaximums(nums) {
			check = (check*131 + x + 1) % 1000000007
		}
	}
	fmt.Printf("100 rounds of 50000-number arrays: checksum %d\n", check)
}
