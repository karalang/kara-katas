// LeetCode #2945: Find Maximum Non-decreasing Array Length -- Go mirror
// of merge.kara (★): prefix sums, the candidate piece ends kept in a
// deque (a slice with a moving head) with rising reach.
package main

import "fmt"

func findMaximumLength(nums []int64) int64 {
	n := len(nums)
	pre := make([]int64, n+1)
	for i := 0; i < n; i++ {
		pre[i+1] = pre[i] + nums[i]
	}
	count := make([]int64, n+1)
	reach := make([]int64, n+1)
	deque := make([]int, 0, n+1)
	head := 0
	deque = append(deque, 0)
	for i := 1; i <= n; i++ {
		for len(deque)-head > 1 && reach[deque[head+1]] <= pre[i] {
			head++
		}
		j := deque[head]
		count[i] = count[j] + 1
		reach[i] = 2*pre[i] - pre[j]
		for len(deque) > head && reach[deque[len(deque)-1]] >= reach[i] {
			deque = deque[:len(deque)-1]
		}
		deque = append(deque, i)
	}
	return count[n]
}

var seed int64 = 2945

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	const count, rounds = 50, 4
	cases := make([][]int64, count)
	for c := range cases {
		cases[c] = make([]int64, 100000)
		for k := range cases[c] {
			cases[c][k] = 1 + nextRandom()%100000
		}
	}
	var check int64
	for round := int64(0); round < rounds; round++ {
		for _, nums := range cases {
			check = (check*31 + findMaximumLength(nums) + round) % 1000000007
		}
	}
	fmt.Printf("%d arrays of 100000 numbers, %d rounds: checksum %d\n", count, rounds, check)
}
