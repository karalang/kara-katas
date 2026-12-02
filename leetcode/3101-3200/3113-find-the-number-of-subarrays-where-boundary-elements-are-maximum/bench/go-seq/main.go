// LeetCode #3113 bench -- the ★ arm: a strictly falling stack of
// (value, copies); each value pops the smaller ones, joins an equal top
// or starts its own entry, and ends as many subarrays as the top's
// copies.
package main

import "fmt"

type entry struct {
	value, copies int64
}

func numberOfSubarrays(nums []int64) int64 {
	stack := []entry{}
	count := int64(0)
	for _, x := range nums {
		for len(stack) > 0 && stack[len(stack)-1].value < x {
			stack = stack[:len(stack)-1]
		}
		if len(stack) > 0 && stack[len(stack)-1].value == x {
			stack[len(stack)-1].copies++
		} else {
			stack = append(stack, entry{x, 1})
		}
		count += stack[len(stack)-1].copies
	}
	return count
}

var seed int64 = 3113

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, n := 20, 500000
	// values from 1 to 1000, so equal values meet often
	cases := make([][]int64, count)
	for c := range cases {
		cases[c] = make([]int64, n)
		for j := range cases[c] {
			cases[c][j] = 1 + nextRandom()%1000
		}
	}
	check := int64(0)
	for _, nums := range cases {
		check = (check*31 + numberOfSubarrays(nums)) % 1000000007
	}
	fmt.Printf("%d arrays of %d values: checksum %d\n", count, n, check)
}
