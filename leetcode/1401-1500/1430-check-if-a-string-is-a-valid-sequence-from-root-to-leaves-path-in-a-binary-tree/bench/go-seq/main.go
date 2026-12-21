// LeetCode #1430 bench -- Go: the star arm (DFS stack) on 50 rounds
// of a 100000-node heap tree with 0/1 values against a fixed 17-long
// sequence, LCG-drawn.
package main

import "fmt"

func isValidSequence(val []int32, left, right []int64, arr []int32) bool {
	if len(val) == 0 || len(arr) == 0 {
		return false
	}
	type frame struct {
		node  int64
		index int64
	}
	stack := []frame{{0, 0}}
	for len(stack) > 0 {
		top := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		node := top.node
		index := top.index
		if val[node] != arr[index] {
			continue
		}
		isLeaf := left[node] == -1 && right[node] == -1
		if isLeaf {
			if index == int64(len(arr))-1 {
				return true
			}
			continue
		}
		if index == int64(len(arr))-1 {
			continue
		}
		if left[node] != -1 {
			stack = append(stack, frame{left[node], index + 1})
		}
		if right[node] != -1 {
			stack = append(stack, frame{right[node], index + 1})
		}
	}
	return false
}

func main() {
	var seed int64 = 1430
	arr := make([]int32, 17)
	for i := range arr {
		seed = (seed*1103515245 + 12345) % 2147483648
		arr[i] = int32((seed / 65536) % 2)
	}
	var n int64 = 100000
	left := make([]int64, n)
	right := make([]int64, n)
	for i := int64(0); i < n; i++ {
		if 2*i+1 < n {
			left[i] = 2*i + 1
		} else {
			left[i] = -1
		}
		if 2*i+2 < n {
			right[i] = 2*i + 2
		} else {
			right[i] = -1
		}
	}
	var check int64
	for round := 0; round < 50; round++ {
		val := make([]int32, n)
		for i := range val {
			seed = (seed*1103515245 + 12345) % 2147483648
			val[i] = int32((seed / 65536) % 2)
		}
		got := isValidSequence(val, left, right, arr)
		var bit int64
		if got {
			bit = 1
		}
		check = (check*131 + bit) % 1000000007
	}
	fmt.Printf("50 rounds of 100000 nodes: checksum %d\n", check)
}
