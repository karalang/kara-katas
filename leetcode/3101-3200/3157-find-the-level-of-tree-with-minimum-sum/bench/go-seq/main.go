// LeetCode #3157 -- the bench in Go, the ★ arm over nodes on Go's
// collected heap, the same four trees of 10^5 nodes and 50 rounds. Each
// level's nodes go in a fresh slice.
package main

import "fmt"

type TreeNode struct {
	Val         int32
	Left, Right *TreeNode
}

func minimumLevel(root *TreeNode) int64 {
	var level []*TreeNode
	if root != nil {
		level = append(level, root)
	}
	var best, bestSum, depth int64
	for len(level) > 0 {
		depth++
		var sum int64
		var next []*TreeNode
		for _, n := range level {
			sum += int64(n.Val)
			if n.Left != nil {
				next = append(next, n.Left)
			}
			if n.Right != nil {
				next = append(next, n.Right)
			}
		}
		if best == 0 || sum < bestSum {
			best, bestSum = depth, sum
		}
		level = next
	}
	return best
}

var seed int64 = 3157

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func draw(top int64) int64 {
	hi := nextRandom()
	lo := nextRandom()
	return (hi*32768 + lo) % top
}

// grow hangs a new node at a random free place below the tree's nodes.
func grow(nodes []*TreeNode, top int64) []*TreeNode {
	c := &TreeNode{Val: int32(1 + draw(top))}
	for {
		at := nodes[draw(int64(len(nodes)))]
		if nextRandom()%2 == 0 {
			if at.Left == nil {
				at.Left = c
				break
			}
		} else if at.Right == nil {
			at.Right = c
			break
		}
	}
	return append(nodes, c)
}

func main() {
	tops := []int64{1000000000, 1000, 10, 2}
	trees := make([][]*TreeNode, 0, 4)
	for _, top := range tops {
		nodes := []*TreeNode{{Val: int32(1 + draw(top))}}
		for i := 1; i < 100000; i++ {
			nodes = grow(nodes, top)
		}
		trees = append(trees, nodes)
	}
	var total, check int64
	for round := 0; round < 50; round++ {
		for j := range trees {
			trees[j] = grow(trees[j], tops[j])
			level := minimumLevel(trees[j][0])
			total += level
			check = (check*31 + level) % 1000000007
		}
	}
	fmt.Printf("50 rounds over 4 trees of 10^5 nodes: levels total %d, checksum %d\n", total, check)
}
