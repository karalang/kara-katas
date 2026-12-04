// LeetCode #3321 -- the bench in Go, the ★ arm: two ordered sets of
// (count, value) pairs, top the x best with their sum kept and rest the
// others; a value's pair taken out before its count changes and put back
// after, and the two rebalanced. The counts in a map. 12 arrays of 100000
// numbers. Go has no ordered set, so each set is a treap written out,
// its key the pair packed into one integer (count, then value).
package main

import "fmt"

type node struct {
	key         int64
	prio        uint32
	left, right int32
}

type treap struct {
	pool  []node
	free  int32
	rng   uint32
	found bool
}

func (t *treap) xorshift() uint32 {
	t.rng ^= t.rng << 13
	t.rng ^= t.rng >> 17
	t.rng ^= t.rng << 5
	return t.rng
}

func (t *treap) rotateRight(at int32) int32 {
	l := t.pool[at].left
	t.pool[at].left = t.pool[l].right
	t.pool[l].right = at
	return l
}

func (t *treap) rotateLeft(at int32) int32 {
	r := t.pool[at].right
	t.pool[at].right = t.pool[r].left
	t.pool[r].left = at
	return r
}

func (t *treap) insert(at int32, key int64) int32 {
	if at < 0 {
		n := node{key, t.xorshift(), -1, -1}
		if t.free >= 0 {
			at = t.free
			t.free = t.pool[at].left
			t.pool[at] = n
		} else {
			at = int32(len(t.pool))
			t.pool = append(t.pool, n)
		}
		return at
	}
	if key < t.pool[at].key {
		t.pool[at].left = t.insert(t.pool[at].left, key)
		if t.pool[t.pool[at].left].prio > t.pool[at].prio {
			at = t.rotateRight(at)
		}
	} else if key > t.pool[at].key {
		t.pool[at].right = t.insert(t.pool[at].right, key)
		if t.pool[t.pool[at].right].prio > t.pool[at].prio {
			at = t.rotateLeft(at)
		}
	}
	return at
}

func (t *treap) erase(at int32, key int64) int32 {
	if at < 0 {
		return at
	}
	if key < t.pool[at].key {
		t.pool[at].left = t.erase(t.pool[at].left, key)
		return at
	}
	if key > t.pool[at].key {
		t.pool[at].right = t.erase(t.pool[at].right, key)
		return at
	}
	t.found = true
	l, r := t.pool[at].left, t.pool[at].right
	if l < 0 || r < 0 {
		t.pool[at].left = t.free
		t.free = at
		if l < 0 {
			return r
		}
		return l
	}
	if t.pool[l].prio > t.pool[r].prio {
		at = t.rotateRight(at)
		t.pool[at].right = t.erase(t.pool[at].right, key)
	} else {
		at = t.rotateLeft(at)
		t.pool[at].left = t.erase(t.pool[at].left, key)
	}
	return at
}

func (t *treap) lowest(at int32) int64 {
	for t.pool[at].left >= 0 {
		at = t.pool[at].left
	}
	return t.pool[at].key
}

func (t *treap) highest(at int32) int64 {
	for t.pool[at].right >= 0 {
		at = t.pool[at].right
	}
	return t.pool[at].key
}

func pack(count, value int64) int64 { return count<<32 | value }
func worth(key int64) int64         { return (key >> 32) * (key & 0xffffffff) }

type window struct {
	t               *treap
	top, rest       int32
	topLen, restLen int64
	sum, x          int64
}

func (w *window) takeOut(pair int64) {
	w.t.found = false
	w.top = w.t.erase(w.top, pair)
	if w.t.found {
		w.topLen--
		w.sum -= worth(pair)
	} else {
		w.rest = w.t.erase(w.rest, pair)
		if w.t.found {
			w.restLen--
		}
	}
}

func (w *window) putIn(pair int64) {
	w.top = w.t.insert(w.top, pair)
	w.topLen++
	w.sum += worth(pair)
	if w.topLen > w.x {
		low := w.t.lowest(w.top)
		w.top = w.t.erase(w.top, low)
		w.topLen--
		w.sum -= worth(low)
		w.rest = w.t.insert(w.rest, low)
		w.restLen++
	}
}

func (w *window) settle() {
	for w.topLen < w.x && w.restLen > 0 {
		high := w.t.highest(w.rest)
		w.rest = w.t.erase(w.rest, high)
		w.restLen--
		w.putIn(high)
	}
	if w.topLen > 0 && w.restLen > 0 {
		low, high := w.t.lowest(w.top), w.t.highest(w.rest)
		if high > low {
			w.top = w.t.erase(w.top, low)
			w.topLen--
			w.sum -= worth(low)
			w.rest = w.t.erase(w.rest, high)
			w.rest = w.t.insert(w.rest, low)
			w.putIn(high)
		}
	}
}

func findXSum(nums []int64, k, x int64) []int64 {
	count := map[int64]int64{}
	w := &window{t: &treap{free: -1, rng: 2463534242}, top: -1, rest: -1, x: x}
	var sums []int64
	for i := int64(0); i < int64(len(nums)); i++ {
		v := nums[i]
		c := count[v]
		if c > 0 {
			w.takeOut(pack(c, v))
		}
		count[v] = c + 1
		w.putIn(pack(c+1, v))
		if i >= k {
			u := nums[i-k]
			d := count[u]
			w.takeOut(pack(d, u))
			if d > 1 {
				count[u] = d - 1
				w.rest = w.t.insert(w.rest, pack(d-1, u))
				w.restLen++
			} else {
				delete(count, u)
			}
		}
		w.settle()
		if i+1 >= k {
			sums = append(sums, w.sum)
		}
	}
	return sums
}

var seed int64 = 3321

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func draw(top int64) int64 {
	a := nextRandom()
	b := nextRandom()
	return 1 + (a*32768+b)%top
}

func main() {
	// 12 arrays of 100000 numbers, the constraints' most, each from 1 to a
	// top of 10^9, 10^4 or 100 in turn, with k from 1 to 100000 and x from
	// 1 to the smaller of k and 1000, all drawn before any is answered
	tops := []int64{1000000000, 10000, 100}
	type tcase struct {
		nums []int64
		k, x int64
	}
	var cases []tcase
	for i := 0; i < 12; i++ {
		top := tops[i%3]
		nums := make([]int64, 100000)
		for j := range nums {
			nums[j] = draw(top)
		}
		k := 1 + nextRandom()%100000
		x := 1 + nextRandom()%min(k, 1000)
		cases = append(cases, tcase{nums, k, x})
	}
	var total, check int64
	for _, c := range cases {
		for _, s := range findXSum(c.nums, c.k, c.x) {
			total += s
			check = (check*31 + s) % 1000000007
		}
	}
	fmt.Printf("%d arrays of 100000 numbers: sum %d, checksum %d\n", len(cases), total, check)
}
