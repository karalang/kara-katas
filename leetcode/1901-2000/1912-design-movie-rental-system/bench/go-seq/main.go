// LeetCode #1912: Design Movie Rental System --
// the bench in Go: the ★ arm over 12 rounds, as movie_renting_system.kara.
// Go has no ordered set, so each set is a treap written out, its key a
// tuple packed into one integer (price, then shop, then movie).
package main

import "fmt"

type node struct {
	key         int64
	prio        uint32
	left, right int32
}

type treaps struct {
	pool     []node
	freeList int32
	rng      uint32
}

func (t *treaps) xorshift() uint32 {
	t.rng ^= t.rng << 13
	t.rng ^= t.rng >> 17
	t.rng ^= t.rng << 5
	return t.rng
}

func (t *treaps) rotateRight(r int32) int32 {
	l := t.pool[r].left
	t.pool[r].left = t.pool[l].right
	t.pool[l].right = r
	return l
}

func (t *treaps) rotateLeft(l int32) int32 {
	r := t.pool[l].right
	t.pool[l].right = t.pool[r].left
	t.pool[r].left = l
	return r
}

func (t *treaps) insert(r int32, key int64) int32 {
	if r < 0 {
		n := node{key, t.xorshift(), -1, -1}
		if t.freeList >= 0 {
			at := t.freeList
			t.freeList = t.pool[at].left
			t.pool[at] = n
			return at
		}
		t.pool = append(t.pool, n)
		return int32(len(t.pool) - 1)
	}
	if key < t.pool[r].key {
		l := t.insert(t.pool[r].left, key)
		t.pool[r].left = l
		if t.pool[l].prio > t.pool[r].prio {
			r = t.rotateRight(r)
		}
	} else if key > t.pool[r].key {
		g := t.insert(t.pool[r].right, key)
		t.pool[r].right = g
		if t.pool[g].prio > t.pool[r].prio {
			r = t.rotateLeft(r)
		}
	}
	return r
}

func (t *treaps) erase(r int32, key int64) int32 {
	if r < 0 {
		return r
	}
	if key < t.pool[r].key {
		t.pool[r].left = t.erase(t.pool[r].left, key)
		return r
	}
	if key > t.pool[r].key {
		t.pool[r].right = t.erase(t.pool[r].right, key)
		return r
	}
	l, g := t.pool[r].left, t.pool[r].right
	if l < 0 || g < 0 {
		t.pool[r].left = t.freeList
		t.freeList = r
		if l < 0 {
			return g
		}
		return l
	}
	if t.pool[l].prio > t.pool[g].prio {
		r = t.rotateRight(r)
		t.pool[r].right = t.erase(t.pool[r].right, key)
	} else {
		r = t.rotateLeft(r)
		t.pool[r].left = t.erase(t.pool[r].left, key)
	}
	return r
}

// the first `most` keys in order, appended to `out`
func (t *treaps) take(r int32, out []int64, most int) []int64 {
	if r < 0 || len(out) == most {
		return out
	}
	out = t.take(t.pool[r].left, out, most)
	if len(out) < most {
		out = append(out, t.pool[r].key)
	}
	return t.take(t.pool[r].right, out, most)
}

const shopBits = 19
const movieBits = 14

type MovieRentingSystem struct {
	t        *treaps
	unrented map[int64]int32
	rented   int32
	price    map[[2]int64]int64
}

func newSystem(n int64, entries [][]int64) *MovieRentingSystem {
	s := &MovieRentingSystem{&treaps{freeList: -1, rng: 2463534242}, map[int64]int32{}, -1, map[[2]int64]int64{}}
	for _, e := range entries {
		shop, movie, p := e[0], e[1], e[2]
		root, ok := s.unrented[movie]
		if !ok {
			root = -1
		}
		s.unrented[movie] = s.t.insert(root, p<<shopBits|shop)
		s.price[[2]int64{shop, movie}] = p
	}
	return s
}

func (s *MovieRentingSystem) search(movie int64) []int64 {
	root, ok := s.unrented[movie]
	if !ok {
		return []int64{}
	}
	keys := s.t.take(root, make([]int64, 0, 5), 5)
	out := make([]int64, len(keys))
	for i, k := range keys {
		out[i] = k & (1<<shopBits - 1)
	}
	return out
}

func (s *MovieRentingSystem) rent(shop, movie int64) {
	p := s.price[[2]int64{shop, movie}]
	s.unrented[movie] = s.t.erase(s.unrented[movie], p<<shopBits|shop)
	s.rented = s.t.insert(s.rented, (p<<shopBits|shop)<<movieBits|movie)
}

func (s *MovieRentingSystem) drop(shop, movie int64) {
	p := s.price[[2]int64{shop, movie}]
	s.rented = s.t.erase(s.rented, (p<<shopBits|shop)<<movieBits|movie)
	s.unrented[movie] = s.t.insert(s.unrented[movie], p<<shopBits|shop)
}

func (s *MovieRentingSystem) report() [][]int64 {
	keys := s.t.take(s.rented, make([]int64, 0, 5), 5)
	out := make([][]int64, len(keys))
	for i, k := range keys {
		out[i] = []int64{k >> movieBits & (1<<shopBits - 1), k & (1<<movieBits - 1)}
	}
	return out
}

var seed int64 = 1912

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func drawnEntries(n, movies int64, count int, mostPrice int64) [][]int64 {
	held := map[[2]int64]bool{}
	entries := [][]int64{}
	for len(entries) < count {
		shop := nextRandom() % n
		movie := 1 + nextRandom()%movies
		if !held[[2]int64{shop, movie}] {
			held[[2]int64{shop, movie}] = true
			entries = append(entries, []int64{shop, movie, 1 + nextRandom()%mostPrice})
		}
	}
	return entries
}

func drawnOps(entries [][]int64, movies int64, calls int) [][]int64 {
	outNow := make([]bool, len(entries))
	ops := [][]int64{}
	for i := 0; i < calls; i++ {
		kind := nextRandom() % 5
		if kind < 2 {
			ops = append(ops, []int64{0, 1 + nextRandom()%(movies+1)})
		} else if kind == 2 {
			ops = append(ops, []int64{3})
		} else {
			k := nextRandom() % int64(len(entries))
			op := int64(1)
			if outNow[k] {
				op = 2
			}
			outNow[k] = !outNow[k]
			ops = append(ops, []int64{op, entries[k][0], entries[k][1]})
		}
	}
	return ops
}

func fold(check int64, answer []int64) int64 {
	c := (check*31 + int64(len(answer))) % 1000000007
	for _, x := range answer {
		c = (c*31 + x + 1) % 1000000007
	}
	return c
}

func main() {
	type workload struct{ entries, ops [][]int64 }
	work := []workload{}
	for i := 0; i < 4; i++ {
		entries := drawnEntries(300000, 100, 100000, 10000)
		work = append(work, workload{entries, drawnOps(entries, 100, 100000)})
	}
	var check int64
	for i := int64(0); i < 12; i++ {
		w := work[(check+i)%4]
		s := newSystem(300000, w.entries)
		for _, op := range w.ops {
			switch op[0] {
			case 0:
				check = fold(check, s.search(op[1]))
			case 1:
				s.rent(op[1], op[2])
			case 2:
				s.drop(op[1], op[2])
			default:
				for _, pair := range s.report() {
					check = fold(check, pair)
				}
			}
		}
	}
	fmt.Printf("12 rounds: checksum %d\n", check)
}
