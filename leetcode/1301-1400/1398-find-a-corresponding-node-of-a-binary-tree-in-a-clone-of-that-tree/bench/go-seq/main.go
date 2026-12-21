// LeetCode #1398 bench -- Go: the star arm, parallel DFS of original
// and clone (trees as left/right child arrays, clone ids permuted).
package main

import "fmt"

func solve(left, right, cleft, cright []int32, croot, target int64) int64 {
	stack := [][2]int64{{0, croot}}
	for len(stack) > 0 {
		top := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		node, clone := top[0], top[1]
		if node == target {
			return clone
		}
		if left[node] >= 0 {
			stack = append(stack, [2]int64{int64(left[node]), int64(cleft[clone])})
		}
		if right[node] >= 0 {
			stack = append(stack, [2]int64{int64(right[node]), int64(cright[clone])})
		}
	}
	return -1
}

func drawn(seed *int64, n int64) ([]int32, []int32, []int32, []int32, int64) {
	left := make([]int32, n)
	right := make([]int32, n)
	for i := range left {
		left[i] = -1
		right[i] = -1
	}
	for i := int64(1); i < n; i++ {
		parent := (i - 1) / 2
		if i%2 == 1 {
			left[parent] = int32(i)
		} else {
			right[parent] = int32(i)
		}
	}
	perm := make([]int64, n)
	for i := range perm {
		perm[i] = int64(i)
	}
	for i := n - 1; i > 0; i-- {
		*seed = (*seed*1103515245 + 12345) % 2147483648
		j := (*seed / 65536) % (i + 1)
		perm[i], perm[j] = perm[j], perm[i]
	}
	cleft := make([]int32, n)
	cright := make([]int32, n)
	for i := range cleft {
		cleft[i] = -1
		cright[i] = -1
	}
	for node := int64(0); node < n; node++ {
		if left[node] >= 0 {
			cleft[perm[node]] = int32(perm[left[node]])
		}
		if right[node] >= 0 {
			cright[perm[node]] = int32(perm[right[node]])
		}
	}
	return left, right, cleft, cright, perm[0]
}

func main() {
	var seed int64 = 1398
	var check int64 = 0
	for round := 0; round < 200; round++ {
		left, right, cleft, cright, croot := drawn(&seed, 100000)
		check = (check*131 + solve(left, right, cleft, cright, croot, 99999)) % 1000000007
	}
	fmt.Printf("1398 bench checksum %d\n", check)
}
