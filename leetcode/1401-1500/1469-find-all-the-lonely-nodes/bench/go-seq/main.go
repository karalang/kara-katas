// LeetCode #1469 bench -- Go: the star arm (DFS), same workload.
package main

import (
	"fmt"
	"sort"
)

func lonelyNodes(val, left, right []int64) []int64 {
	out := []int64{}
	stack := []int64{0}
	for len(stack) > 0 {
		node := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		l, r := left[node], right[node]
		if (l >= 0) != (r >= 0) {
			if l >= 0 {
				out = append(out, val[l])
			} else {
				out = append(out, val[r])
			}
		}
		if l >= 0 {
			stack = append(stack, l)
		}
		if r >= 0 {
			stack = append(stack, r)
		}
	}
	sort.Slice(out, func(i, j int) bool { return out[i] < out[j] })
	return out
}

func main() {
	n := int64(100000)
	left := make([]int64, n)
	right := make([]int64, n)
	for i := int64(0); i < n; i++ {
		left[i] = -1
		if 2*i+1 < n {
			left[i] = 2*i + 1
		}
		right[i] = -1
		if 2*i+2 < n {
			right[i] = 2*i + 2
		}
	}
	seed := int64(1469)
	check := int64(0)
	for round := 0; round < 200; round++ {
		val := make([]int64, n)
		for i := range val {
			seed = (seed*1103515245 + 12345) % 2147483648
			val[i] = (seed / 65536) % 1000
		}
		got := lonelyNodes(val, left, right)
		var sum int64
		for _, x := range got {
			sum += x
		}
		check = (check*131 + int64(len(got))*100000 + sum) % 1000000007
	}
	fmt.Printf("200 rounds of 100000 nodes: checksum %d\n", check)
}
