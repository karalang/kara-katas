// LeetCode #2583: Kth Largest Sum in a Binary Tree -- the ★ arm in Go,
// benched: the same level walk and the same workload as sums.kara.
package main

import (
	"fmt"
	"sort"
)

type TreeNode struct {
	Val   int32
	Left  *TreeNode
	Right *TreeNode
}

func kthLargestLevelSum(root *TreeNode, k int64) int64 {
	var sums []int64
	var level []*TreeNode
	if root != nil {
		level = append(level, root)
	}
	for len(level) > 0 {
		var sum int64
		var next []*TreeNode
		for _, node := range level {
			sum += int64(node.Val)
			if node.Left != nil {
				next = append(next, node.Left)
			}
			if node.Right != nil {
				next = append(next, node.Right)
			}
		}
		sums = append(sums, sum)
		level = next
	}
	if int64(len(sums)) < k {
		return -1
	}
	sort.Slice(sums, func(a, b int) bool { return sums[a] > sums[b] })
	return sums[k-1]
}

var seed int64 = 2583

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func wide() int64 {
	hi := nextRandom()
	return hi*32768 + nextRandom()
}

func randomNodes(n int64) []*TreeNode {
	nodes := make([]*TreeNode, n)
	for i := range nodes {
		nodes[i] = &TreeNode{Val: int32(wide()%1000000 + 1)}
	}
	for k := int64(1); k < n; k++ {
		at := nodes[wide()%k]
		for {
			if nextRandom()%2 == 0 {
				if at.Left != nil {
					at = at.Left
				} else {
					at.Left = nodes[k]
					break
				}
			} else {
				if at.Right != nil {
					at = at.Right
				} else {
					at.Right = nodes[k]
					break
				}
			}
		}
	}
	return nodes
}

func main() {
	trees := make([][]*TreeNode, 4)
	for t := range trees {
		trees[t] = randomNodes(100000)
	}
	count := int64(len(trees))
	var check int64
	for pass := int64(0); pass < 40; pass++ {
		for t := range trees {
			node := trees[t][wide()%100000]
			node.Val = int32(wide()%1000000 + 1)
		}
		start := check % count
		for i := int64(0); i < count; i++ {
			k := nextRandom()%20 + 1
			sum := kthLargestLevelSum(trees[(start+i)%count][0], k)
			check = (check*31 + sum + 1 + pass) % 1000000007
		}
	}
	fmt.Printf("40 passes over 4 trees of 100000 nodes: checksum %d\n", check)
}
