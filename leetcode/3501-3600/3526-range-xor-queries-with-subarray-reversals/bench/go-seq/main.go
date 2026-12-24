// LeetCode #3526 bench -- Go: the star
// arm (implicit treap with lazy
// reversal) on 10 cases of n = 20000
// elements and q = 20000 queries from
// the LCG (seed 3526). Values are
// (r * 32749) % 1000000000; each query
// draws type, two positions and a
// value. Generation is inside the
// timed region. The checksum folds in
// each recorded answer.
package main

import "fmt"

type Node struct {
	val    int64
	prio   int64
	sz     int64
	xorsum int64
	rev    bool
	left   *Node
	right  *Node
}

func getSz(t *Node) int64 {
	if t == nil {
		return 0
	}
	return t.sz
}

func getXor(t *Node) int64 {
	if t == nil {
		return 0
	}
	return t.xorsum
}

func upd(t *Node) {
	t.sz = 1 + getSz(t.left) + getSz(t.right)
	t.xorsum = getXor(t.left) ^ t.val ^ getXor(t.right)
}

func push(t *Node) {
	if t.rev {
		t.left, t.right = t.right, t.left
		if t.left != nil {
			t.left.rev = !t.left.rev
		}
		if t.right != nil {
			t.right.rev = !t.right.rev
		}
		t.rev = false
	}
}

// split cuts after the first k elements.
func split(t *Node, k int64) (*Node, *Node) {
	if t == nil {
		return nil, nil
	}
	push(t)
	if getSz(t.left) >= k {
		l, r := split(t.left, k)
		t.left = r
		upd(t)
		return l, t
	}
	l, r := split(t.right, k-getSz(t.left)-1)
	t.right = l
	upd(t)
	return t, r
}

func merge(a, b *Node) *Node {
	if a == nil {
		return b
	}
	if b == nil {
		return a
	}
	if a.prio < b.prio {
		push(a)
		a.right = merge(a.right, b)
		upd(a)
		return a
	}
	push(b)
	b.left = merge(a, b.left)
	upd(b)
	return b
}

func getResults(nums []int64, queries [][]int64) []int64 {
	var root *Node
	for i, val := range nums {
		root = merge(root, &Node{
			val:    val,
			prio:   ((int64(i) + 1) * 2654435761) % 2147483647,
			sz:     1,
			xorsum: val,
		})
	}
	var ans []int64
	for _, q := range queries {
		if q[0] == 1 {
			a, bc := split(root, q[1])
			b, c := split(bc, 1)
			if b != nil {
				b.val = q[2]
				upd(b)
			}
			root = merge(a, merge(b, c))
		} else if q[0] == 2 {
			a, bc := split(root, q[1])
			b, c := split(bc, q[2]-q[1]+1)
			ans = append(ans, getXor(b))
			root = merge(a, merge(b, c))
		} else {
			a, bc := split(root, q[1])
			b, c := split(bc, q[2]-q[1]+1)
			if b != nil {
				b.rev = !b.rev
			}
			root = merge(a, merge(b, c))
		}
	}
	return ans
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func main() {
	var seed int64 = 3526
	var check int64
	for c := 0; c < 10; c++ {
		nums := make([]int64, 20000)
		for i := range nums {
			nums[i] = (nextRandom(&seed) * 32749) % 1000000000
		}
		queries := make([][]int64, 20000)
		for i := range queries {
			t := 1 + nextRandom(&seed)%3
			x := nextRandom(&seed)
			y := nextRandom(&seed)
			v := nextRandom(&seed)
			if t == 1 {
				queries[i] = []int64{1, x % 20000,
					(v * 32749) % 1000000000}
			} else {
				lo, hi := x%20000, y%20000
				if lo > hi {
					lo, hi = hi, lo
				}
				queries[i] = []int64{t, lo, hi}
			}
		}
		for _, x := range getResults(nums, queries) {
			check = (check*131 + x) % 1000000007
		}
	}
	fmt.Printf("10 cases: checksum %d\n", check)
}
