// LeetCode #3073 -- the bench twin of triplet.kara in Go: the values
// before in a treap written out, as Go has no ordered set.
package main

import (
	"fmt"
	"math"
)

type node struct {
	key         int64
	prio        uint32
	left, right int32
}

type treap struct {
	pool []node
	rng  uint32
	root int32
}

func (t *treap) xorshift() uint32 {
	t.rng ^= t.rng << 13
	t.rng ^= t.rng >> 17
	t.rng ^= t.rng << 5
	return t.rng
}

func (t *treap) rotateRight(x int32) int32 {
	l := t.pool[x].left
	t.pool[x].left = t.pool[l].right
	t.pool[l].right = x
	return l
}

func (t *treap) rotateLeft(x int32) int32 {
	r := t.pool[x].right
	t.pool[x].right = t.pool[r].left
	t.pool[r].left = x
	return r
}

func (t *treap) insert(x int32, key int64) int32 {
	if x < 0 {
		t.pool = append(t.pool, node{key, t.xorshift(), -1, -1})
		return int32(len(t.pool) - 1)
	}
	if key < t.pool[x].key {
		l := t.insert(t.pool[x].left, key)
		t.pool[x].left = l
		if t.pool[l].prio > t.pool[x].prio {
			x = t.rotateRight(x)
		}
	} else if key > t.pool[x].key {
		r := t.insert(t.pool[x].right, key)
		t.pool[x].right = r
		if t.pool[r].prio > t.pool[x].prio {
			x = t.rotateLeft(x)
		}
	}
	return x
}

// the largest key < key, and whether there is one
func (t *treap) lower(key int64) (int64, bool) {
	best, found := int64(0), false
	for x := t.root; x >= 0; {
		if t.pool[x].key < key {
			best, found = t.pool[x].key, true
			x = t.pool[x].right
		} else {
			x = t.pool[x].left
		}
	}
	return best, found
}

func maximumTripletValue(nums []int64, t *treap) int64 {
	n := len(nums)
	largestAfter := make([]int64, n)
	largestAfter[n-1] = math.MinInt64
	for j := n - 2; j >= 0; j-- {
		largestAfter[j] = max(largestAfter[j+1], nums[j+1])
	}
	t.pool = t.pool[:0]
	t.rng = 2463534242
	t.root = t.insert(-1, nums[0])
	best := int64(math.MinInt64)
	for j := 1; j < n-1; j++ {
		v := nums[j]
		if largestAfter[j] > v {
			if first, ok := t.lower(v); ok {
				best = max(best, first-v+largestAfter[j])
			}
		}
		t.root = t.insert(t.root, v)
	}
	return best
}

var seed int64 = 3073

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	count, size, rounds := 100, 10000, 2
	cases := make([][]int64, 0, count)
	for c := 0; c < count; c++ {
		nums := make([]int64, 0, size)
		for i := 0; i < size; i++ {
			hi := nextRandom()
			nums = append(nums, 1+(hi*32768+nextRandom())%1000000000)
		}
		cases = append(cases, nums)
	}
	t := &treap{pool: make([]node, 0, size)}
	check := int64(0)
	for round := 0; round < rounds; round++ {
		for _, nums := range cases {
			check = (check*31 + maximumTripletValue(nums, t)%1000000007 + int64(round)) % 1000000007
		}
	}
	fmt.Printf("%d arrays of %d values, %d rounds: checksum %d\n", count, size, rounds, check)
}
