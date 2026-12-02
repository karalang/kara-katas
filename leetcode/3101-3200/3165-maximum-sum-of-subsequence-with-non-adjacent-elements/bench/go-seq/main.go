// Mirror of subsequence.kara's bench (the ★ arm).
package main

import "fmt"

const mod = 1000000007

var seed int64 = 3165

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func value() int64 {
	hi := nextRandom()
	lo := nextRandom()
	v := (hi*32768 + lo) % 100001
	if nextRandom()%2 == 0 {
		return v
	}
	return -v
}

// best[2*first+last]: first / last 1 when that end may be taken
type node struct {
	best [4]int64
}

func leaf(v int64) node {
	return node{[4]int64{0, 0, 0, max(v, 0)}}
}

func join(left, right *node) node {
	var n node
	for first := 0; first < 2; first++ {
		for last := 0; last < 2; last++ {
			throughLeft := left.best[2*first+1] + right.best[last]
			throughRight := left.best[2*first] + right.best[2+last]
			n.best[2*first+last] = max(throughLeft, throughRight)
		}
	}
	return n
}

func build(tree []node, nums []int64, at, lo, hi int) {
	if lo == hi {
		tree[at] = leaf(nums[lo])
		return
	}
	mid := (lo + hi) / 2
	build(tree, nums, 2*at, lo, mid)
	build(tree, nums, 2*at+1, mid+1, hi)
	tree[at] = join(&tree[2*at], &tree[2*at+1])
}

func update(tree []node, at, lo, hi, pos int, v int64) {
	if lo == hi {
		tree[at] = leaf(v)
		return
	}
	mid := (lo + hi) / 2
	if pos <= mid {
		update(tree, 2*at, lo, mid, pos, v)
	} else {
		update(tree, 2*at+1, mid+1, hi, pos, v)
	}
	tree[at] = join(&tree[2*at], &tree[2*at+1])
}

type query struct {
	pos int
	x   int64
}

func maximumSumSubsequence(nums []int64, queries []query) int64 {
	n := len(nums)
	tree := make([]node, 4*n)
	for i := range tree {
		tree[i] = leaf(0)
	}
	build(tree, nums, 1, 0, n-1)
	var sum int64
	for _, q := range queries {
		update(tree, 1, 0, n-1, q.pos, q.x)
		sum = (sum + tree[1].best[3]) % mod
	}
	return sum
}

func main() {
	type kase struct {
		nums    []int64
		queries []query
	}
	cases := make([]kase, 0, 3)
	for c := 0; c < 3; c++ {
		nums := make([]int64, 50000)
		for i := range nums {
			nums[i] = value()
		}
		queries := make([]query, 50000)
		for i := range queries {
			hi := nextRandom()
			lo := nextRandom()
			pos := int((hi*32768 + lo) % 50000)
			queries[i] = query{pos, value()}
		}
		cases = append(cases, kase{nums, queries})
	}
	var total, check int64
	for _, cs := range cases {
		sum := maximumSumSubsequence(cs.nums, cs.queries)
		total += sum
		check = (check*31 + sum) % mod
	}
	fmt.Printf("3 cases of 50000 values and 50000 queries: sum %d, checksum %d\n", total, check)
}
