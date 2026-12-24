// LeetCode #2689 bench -- Go: the star arm (iterative
// descent on the stored lengths) on one balanced rope of
// 8192 leaves of 8 lowercase letters each from the LCG at
// seed 2689 (65536 characters), built once, then 500000
// random k queries from the same LCG stream; each query
// folds k and the answer's character code into the checksum.
// Generation and tree building are inside the timed region.

package main

import "fmt"

type ropeTreeNode struct {
	length int
	val    string
	left   *ropeTreeNode
	right  *ropeTreeNode
}

func leaf(s string) *ropeTreeNode {
	return &ropeTreeNode{length: 0, val: s}
}

func subtreeLen(node *ropeTreeNode) int {
	if node.length > 0 {
		return node.length
	}
	return len(node.val)
}

func internal(left, right *ropeTreeNode) *ropeTreeNode {
	total := 0
	if left != nil {
		total += subtreeLen(left)
	}
	if right != nil {
		total += subtreeLen(right)
	}
	return &ropeTreeNode{length: total, val: "",
		left: left, right: right}
}

func buildBalanced(leaves []string, lo, hi int) *ropeTreeNode {
	if hi-lo == 1 {
		return leaf(leaves[lo])
	}
	mid := (lo + hi) / 2
	return internal(buildBalanced(leaves, lo, mid),
		buildBalanced(leaves, mid, hi))
}

func getKthCharacter(root *ropeTreeNode, k int) byte {
	node := root
	for {
		if node.length == 0 {
			return node.val[k-1]
		}
		leftLen := 0
		if node.left != nil {
			leftLen = subtreeLen(node.left)
		}
		if k <= leftLen {
			node = node.left
		} else {
			k -= leftLen
			node = node.right
		}
	}
}

var seed int64 = 2689

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func fold(check, got int64) int64 {
	return (check*131 + got) % 1000000007
}

func main() {
	alphabet := "abcdefghijklmnopqrstuvwxyz"
	leaves := make([]string, 0, 8192)
	for i := 0; i < 8192; i++ {
		buf := make([]byte, 8)
		for j := 0; j < 8; j++ {
			buf[j] = alphabet[nextRandom()%26]
		}
		leaves = append(leaves, string(buf))
	}
	root := buildBalanced(leaves, 0, 8192)
	var check int64
	for q := 0; q < 500000; q++ {
		k := 1 + int(nextRandom()%65536)
		check = fold(fold(check, int64(k)),
			int64(getKthCharacter(root, k)))
	}
	fmt.Printf("8192 leaves, 500000 queries: checksum %d\n", check)
}
