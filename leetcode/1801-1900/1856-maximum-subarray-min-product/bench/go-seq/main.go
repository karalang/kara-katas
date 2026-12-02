// LeetCode #1856: Maximum Subarray Min-Product -- the bench in Go: the ★
// arm over 100 calls on 20 lists of 10^5 numbers up to 10^7, built once,
// each call's list drawn from the checksum so far. Each call is handed a
// slice of the list, not a copy.
package main

import "fmt"

func maxSumMinProduct(nums []int64) int64 {
	n := len(nums)
	prefix := make([]int64, n+1)
	for i := 0; i < n; i++ {
		prefix[i+1] = prefix[i] + nums[i]
	}
	left := make([]int, n)
	right := make([]int, n)
	stack := make([]int, 0, n)
	for i := 0; i < n; i++ {
		for len(stack) > 0 && nums[stack[len(stack)-1]] >= nums[i] {
			stack = stack[:len(stack)-1]
		}
		left[i] = -1
		if len(stack) > 0 {
			left[i] = stack[len(stack)-1]
		}
		stack = append(stack, i)
	}
	stack = stack[:0]
	for i := n - 1; i >= 0; i-- {
		for len(stack) > 0 && nums[stack[len(stack)-1]] >= nums[i] {
			stack = stack[:len(stack)-1]
		}
		right[i] = n
		if len(stack) > 0 {
			right[i] = stack[len(stack)-1]
		}
		stack = append(stack, i)
	}
	best := int64(0)
	for i := 0; i < n; i++ {
		v := nums[i] * (prefix[right[i]] - prefix[left[i]+1])
		if v > best {
			best = v
		}
	}
	return best % 1000000007
}

var seed int64 = 1856

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wideRandom() int64 {
	high := nextRandom()
	return high*32768 + nextRandom()
}

func main() {
	lists := make([][]int64, 20)
	for l := range lists {
		v := make([]int64, 100000)
		for i := range v {
			v[i] = 1 + wideRandom()%10000000
		}
		lists[l] = v
	}
	check := int64(0)
	for call := int64(0); call < 100; call++ {
		check = (check*31 + maxSumMinProduct(lists[(check*7+call)%20])) % 1000000007
	}
	fmt.Printf("100 calls: checksum %d\n", check)
}
