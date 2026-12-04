// LeetCode #3319 -- the bench in Go, the ★ arm over nodes on Go's
// collected heap: after the children, a node heads a perfect subtree when
// both children do with the same height; the sizes are sorted falling and
// the k-th read off, or -1. 1500 trees of 2000 nodes.
package main

import (
	"fmt"
	"sort"
)

type TreeNode struct {
	Val         int32
	Left, Right *TreeNode
}

func perfectHeight(node *TreeNode, sizes *[]int64) int64 {
	if node == nil {
		return 0
	}
	left := perfectHeight(node.Left, sizes)
	right := perfectHeight(node.Right, sizes)
	if left < 0 || left != right {
		return -1
	}
	*sizes = append(*sizes, (int64(1)<<(left+1))-1)
	return left + 1
}

func kthLargestPerfectSubtree(root *TreeNode, k int64) int64 {
	var sizes []int64
	perfectHeight(root, &sizes)
	sort.Slice(sizes, func(i, j int) bool { return sizes[i] > sizes[j] })
	if k <= int64(len(sizes)) {
		return sizes[k-1]
	}
	return -1
}

var seed int64 = 3319

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func newNode(val int64) *TreeNode {
	return &TreeNode{Val: int32(val)}
}

func randomTree(count int, percent int64) *TreeNode {
	root := newNode(1 + nextRandom()%2000)
	queue := []*TreeNode{root}
	head := 0
	for head < len(queue) && len(queue) < count {
		node := queue[head]
		head++
		if nextRandom()%100 < percent {
			node.Left = newNode(1 + nextRandom()%2000)
			queue = append(queue, node.Left)
		}
		if len(queue) < count && nextRandom()%100 < percent {
			node.Right = newNode(1 + nextRandom()%2000)
			queue = append(queue, node.Right)
		}
	}
	return root
}

func main() {
	// 1500 trees of 2000 nodes, the constraints' most, each child present
	// with chance 90 to 99 in 100, each asked for k from 1 to 1024, all
	// drawn before any is answered
	type tcase struct {
		tree *TreeNode
		k    int64
	}
	var cases []tcase
	for i := 0; i < 1500; i++ {
		percent := 90 + nextRandom()%10
		tree := randomTree(2000, percent)
		cases = append(cases, tcase{tree, 1 + nextRandom()%1024})
	}
	var total, check int64
	for _, c := range cases {
		size := kthLargestPerfectSubtree(c.tree, c.k)
		total += size
		check = (check*31 + size + 1) % 1000000007
	}
	fmt.Printf("%d trees of 2000 nodes: sum %d, checksum %d\n", len(cases), total, check)
}
