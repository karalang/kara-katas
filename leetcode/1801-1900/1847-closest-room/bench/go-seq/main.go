// LeetCode #1847: Closest Room -- the bench in Go: the ★ arm, with the open
// ids in a treap written out, as Go has no ordered set, over 30 calls, each
// on the first 50000 to 99999 of one list of 10^5 rooms, with ids up to
// 10^7 given out of order and sizes up to 10^7, and on 10^4 queries from
// one list of 10^5, both built once, each call's rooms and the place of its
// queries drawn from the checksum so far. Each call is handed its own copy
// of its rooms and queries.
package main

import (
	"fmt"
	"slices"
)

type node struct {
	key         int64
	prio        uint32
	left, right int32
}

type treap struct {
	pool []node
	rng  uint32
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

func (t *treap) floor(x int32, key int64) int64 {
	best := int64(-1)
	for x >= 0 {
		if t.pool[x].key <= key {
			best = t.pool[x].key
			x = t.pool[x].right
		} else {
			x = t.pool[x].left
		}
	}
	return best
}

func (t *treap) ceiling(x int32, key int64) int64 {
	best := int64(-1)
	for x >= 0 {
		if t.pool[x].key >= key {
			best = t.pool[x].key
			x = t.pool[x].left
		} else {
			x = t.pool[x].right
		}
	}
	return best
}

func closestRoom(rooms [][]int64, queries [][]int64) []int64 {
	bySize := make([]int, len(rooms))
	for i := range bySize {
		bySize[i] = i
	}
	slices.SortStableFunc(bySize, func(a, b int) int {
		x, y := rooms[a][1], rooms[b][1]
		if x > y {
			return -1
		}
		if x < y {
			return 1
		}
		return 0
	})
	asked := make([]int, len(queries))
	for i := range asked {
		asked[i] = i
	}
	slices.SortStableFunc(asked, func(a, b int) int {
		x, y := queries[a][1], queries[b][1]
		if x > y {
			return -1
		}
		if x < y {
			return 1
		}
		return 0
	})
	t := treap{make([]node, 0, len(rooms)), 2463534242}
	root := int32(-1)
	answer := make([]int64, len(queries))
	next := 0
	for _, q := range asked {
		preferred, least := queries[q][0], queries[q][1]
		for next < len(bySize) && rooms[bySize[next]][1] >= least {
			root = t.insert(root, rooms[bySize[next]][0])
			next++
		}
		b, a := t.floor(root, preferred), t.ceiling(root, preferred)
		switch {
		case b >= 0 && a >= 0:
			if a-preferred < preferred-b {
				answer[q] = a
			} else {
				answer[q] = b
			}
		case b >= 0:
			answer[q] = b
		default:
			answer[q] = a
		}
	}
	return answer
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func wideRandom(seed *int64) int64 {
	high := nextRandom(seed)
	return high*32768 + nextRandom(seed)
}

func copyRows(rows [][]int64) [][]int64 {
	out := make([][]int64, len(rows))
	for i, r := range rows {
		out[i] = []int64{r[0], r[1]}
	}
	return out
}

func main() {
	seed := int64(1847)
	ids := make([]int64, 100000)
	for i := range ids {
		ids[i] = int64(i)*97 + 1 + nextRandom(&seed)%97
	}
	for i := int64(99999); i >= 1; i-- {
		j := wideRandom(&seed) % (i + 1)
		ids[i], ids[j] = ids[j], ids[i]
	}
	rooms := make([][]int64, 100000)
	for i, id := range ids {
		rooms[i] = []int64{id, 1 + wideRandom(&seed)%10000000}
	}
	queries := make([][]int64, 100000)
	for i := range queries {
		a := 1 + wideRandom(&seed)%10000000
		b := 1 + wideRandom(&seed)%10000000
		queries[i] = []int64{a, b}
	}
	check := int64(0)
	for call := int64(0); call < 30; call++ {
		n := 50000 + (check+call)%50000
		start := (check*7 + call) % 90000
		answer := closestRoom(copyRows(rooms[:n]), copyRows(queries[start:start+10000]))
		for _, a := range answer {
			check = (check*31 + a + 1) % 1000000007
		}
	}
	fmt.Printf("30 calls: checksum %d\n", check)
}
