// LeetCode #2972: Count the Number of Incremovable Subarrays II -- Go
// mirror of removable.kara (★): two pointers, the kept prefix growing and
// the first suffix start above its last number moving right with it.
package main

import "fmt"

func incremovableSubarrayCount(nums []int64) int64 {
	n := len(nums)
	a := 0
	for a+1 < n && nums[a] < nums[a+1] {
		a++
	}
	if a == n-1 {
		return int64(n) * int64(n+1) / 2
	}
	k := n - 1
	for nums[k-1] < nums[k] {
		k--
	}
	var count int64
	for i := 0; i < a+2; i++ {
		for i > 0 && k < n && nums[k] <= nums[i-1] {
			k++
		}
		count += int64(n - k + 1)
	}
	return count
}

var seed int64 = 2972

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	const count, rounds = 200, 5
	cases := make([][]int64, count)
	for c := range cases {
		v := make([]int64, 100000)
		var x int64
		for i := range v {
			x += 1 + nextRandom()%3
			v[i] = x
		}
		at := nextRandom() % 100000
		v[at] = max(v[at]-5, 1)
		cases[c] = v
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for _, nums := range cases {
			check = (check*31 + incremovableSubarrayCount(nums)%1000000007 + round) % 1000000007
		}
	}
	fmt.Printf("%d lists of 100000 numbers, %d rounds: checksum %d\n", count, rounds, check)
}
