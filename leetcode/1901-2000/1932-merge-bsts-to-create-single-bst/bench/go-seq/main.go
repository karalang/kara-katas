// bench: LeetCode #1932 Merge BSTs to Create Single BST, the ★ arm in Go,
// with Go's maps for the roots and the leaves. The same workload as
// can_merge.kara.
package main

import (
	"fmt"
	"math"
)

type TreeNode struct {
	Val   int32
	Left  *TreeNode
	Right *TreeNode
}

func canMerge(trees []*TreeNode) *TreeNode {
	byRoot := make(map[int32]*TreeNode)
	leaves := make(map[int32]bool)
	for _, t := range trees {
		byRoot[t.Val] = t
		if t.Left != nil {
			leaves[t.Left.Val] = true
		}
		if t.Right != nil {
			leaves[t.Right.Val] = true
		}
	}
	var top *TreeNode
	for _, t := range trees {
		if !leaves[t.Val] {
			if top != nil {
				return nil
			}
			top = t
		}
	}
	if top == nil {
		return nil
	}
	delete(byRoot, top.Val)
	if grow(top, math.MinInt64, math.MaxInt64, byRoot) && len(byRoot) == 0 {
		return top
	}
	return nil
}

func grow(node *TreeNode, lo, hi int64, byRoot map[int32]*TreeNode) bool {
	v := int64(node.Val)
	if v <= lo || v >= hi {
		return false
	}
	if node.Left == nil && node.Right == nil {
		if t, ok := byRoot[node.Val]; ok {
			delete(byRoot, node.Val)
			node.Left = t.Left
			node.Right = t.Right
		}
	}
	if node.Left != nil && !grow(node.Left, lo, v, byRoot) {
		return false
	}
	if node.Right != nil {
		return grow(node.Right, v, hi, byRoot)
	}
	return true
}

func leaf(val int64) *TreeNode { return &TreeNode{Val: int32(val)} }

func smallTree(spec []int64) *TreeNode {
	root := leaf(spec[0])
	if len(spec) > 1 && spec[1] != -1 {
		root.Left = leaf(spec[1])
	}
	if len(spec) > 2 && spec[2] != -1 {
		root.Right = leaf(spec[2])
	}
	return root
}

var seed int64 = 1932

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func randomPieces(n int, top int64) [][]int64 {
	values := []int64{}
	taken := make([]bool, top+1)
	for len(values) < n {
		a := nextRandom()
		b := nextRandom()
		v := 1 + (a*32768+b)%top
		if !taken[v] {
			taken[v] = true
			values = append(values, v)
		}
	}
	left := make([]int, n)
	right := make([]int, n)
	for i := range left {
		left[i], right[i] = -1, -1
	}
	for i := 1; i < n; i++ {
		at := 0
		for {
			if values[i] < values[at] {
				if left[at] == -1 {
					left[at] = i
					break
				}
				at = left[at]
			} else {
				if right[at] == -1 {
					right[at] = i
					break
				}
				at = right[at]
			}
		}
	}
	pieces := [][]int64{}
	for i := 0; i < n; i++ {
		if i == 0 || left[i] != -1 || right[i] != -1 {
			l, r := int64(-1), int64(-1)
			if left[i] != -1 {
				l = values[left[i]]
			}
			if right[i] != -1 {
				r = values[right[i]]
			}
			if r != -1 {
				pieces = append(pieces, []int64{values[i], l, r})
			} else {
				pieces = append(pieces, []int64{values[i], l})
			}
		}
	}
	for i := len(pieces) - 1; i >= 1; i-- {
		j := nextRandom() % int64(i+1)
		pieces[i], pieces[j] = pieces[j], pieces[i]
	}
	if nextRandom()%6 == 1 {
		p := nextRandom() % int64(len(pieces))
		a := nextRandom()
		b := nextRandom()
		pieces[p][1] = 1 + (a*32768+b)%(pieces[p][0]-1)
	}
	return pieces
}

func foldTree(root *TreeNode) int64 {
	var h int64
	queue := []*TreeNode{}
	if root != nil {
		queue = append(queue, root)
	}
	for head := 0; head < len(queue); head++ {
		n := queue[head]
		h = (h*31 + int64(n.Val)) % 1000000007
		if n.Left != nil {
			queue = append(queue, n.Left)
		}
		if n.Right != nil {
			queue = append(queue, n.Right)
		}
	}
	return h
}

func main() {
	sets := [][][]int64{}
	for i := 0; i < 10; i++ {
		sets = append(sets, randomPieces(20000, 50000))
	}
	var check int64
	for call := 0; call < 100; call++ {
		s := sets[check%10]
		trees := make([]*TreeNode, len(s))
		for i, p := range s {
			trees[i] = smallTree(p)
		}
		check = (check*31 + foldTree(canMerge(trees)) + 1) % 1000000007
	}
	fmt.Printf("100 calls: checksum %d\n", check)
}
