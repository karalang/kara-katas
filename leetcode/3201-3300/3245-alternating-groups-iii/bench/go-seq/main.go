// LeetCode #3245 -- the circle breaks wherever two neighbours share a
// colour, and between two breaks lies a run of alternating tiles; a
// run of length L holds L - s + 1 groups of size s when L >= s. The
// breaks are kept sorted, and two Fenwick trees over run lengths hold
// how many runs there are of each length and their total, so a count
// is two suffix sums. A recolouring flips at most two breaks, each
// splitting one run or joining two. With no break at all every tile
// starts a group.
// Here the breaks are a sorted slice, found by binary search and
// shifted with copy, as Go has no sorted set.
package main

import (
	"fmt"
	"sort"
)

var seed int64 = 3245

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

type state struct {
	n      int64
	count  []int64
	total  []int64
	breaks []int64
}

func (s *state) add(length, sign int64) {
	for i := length; i <= s.n; i += i & -i {
		s.count[i] += sign
		s.total[i] += sign * length
	}
}

func (s *state) prefix(length int64) (int64, int64) {
	c, t := int64(0), int64(0)
	for i := length; i > 0; i -= i & -i {
		c += s.count[i]
		t += s.total[i]
	}
	return c, t
}

func (s *state) groups(size int64) int64 {
	allC, allT := s.prefix(s.n)
	shortC, shortT := s.prefix(size - 1)
	return (allT - shortT) - (size-1)*(allC-shortC)
}

func gap(n, from, to int64) int64 {
	if from == to {
		return n
	}
	return (to - from + n) % n
}

func (s *state) neighbours(k int, p int64) (int64, int64) {
	b := s.breaks
	before := b[len(b)-1]
	if k > 0 {
		before = b[k-1]
	}
	after := b[0]
	if k < len(b) {
		after = b[k]
	}
	return before, after
}

func (s *state) setBreak(p int64, on bool) {
	n := s.n
	k := sort.Search(len(s.breaks), func(j int) bool { return s.breaks[j] >= p })
	if on {
		if len(s.breaks) == 0 {
			s.add(n, 1)
		} else {
			before, after := s.neighbours(k, p)
			s.add(gap(n, before, after), -1)
			s.add(gap(n, before, p), 1)
			s.add(gap(n, p, after), 1)
		}
		s.breaks = append(s.breaks, 0)
		copy(s.breaks[k+1:], s.breaks[k:])
		s.breaks[k] = p
	} else {
		s.breaks = append(s.breaks[:k], s.breaks[k+1:]...)
		if len(s.breaks) == 0 {
			s.add(n, -1)
		} else {
			before, after := s.neighbours(k, p)
			s.add(gap(n, before, p), -1)
			s.add(gap(n, p, after), -1)
			s.add(gap(n, before, after), 1)
		}
	}
}

func numberOfAlternatingGroups(colorsIn []int64, queries [][]int64) []int64 {
	n := int64(len(colorsIn))
	colors := append([]int64(nil), colorsIn...)
	s := &state{n: n, count: make([]int64, n+1), total: make([]int64, n+1)}
	for i := int64(0); i < n; i++ {
		if colors[i] == colors[(i+1)%n] {
			s.setBreak(i, true)
		}
	}
	answer := []int64{}
	for _, q := range queries {
		if q[0] == 1 {
			if len(s.breaks) == 0 {
				answer = append(answer, n)
			} else {
				answer = append(answer, s.groups(q[1]))
			}
		} else {
			i, c := q[1], q[2]
			if colors[i] != c {
				left := (i + n - 1) % n
				wasLeft := colors[left] == colors[i]
				wasRight := colors[i] == colors[(i+1)%n]
				colors[i] = c
				s.setBreak(left, !wasLeft)
				s.setBreak(i, !wasRight)
			}
		}
	}
	return answer
}

func benchCase(n, count int64) ([]int64, [][]int64) {
	// an alternating circle with about one tile in 64 flipped, then
	// count queries, a count or a recolouring on a coin flip; a size
	// from 3 to 202, a tile and a colour at random
	colors := make([]int64, n)
	for i := int64(0); i < n; i++ {
		flip := int64(0)
		if nextRandom()%64 == 0 {
			flip = 1
		}
		colors[i] = (i + flip) % 2
	}
	queries := make([][]int64, 0, count)
	for k := int64(0); k < count; k++ {
		if nextRandom()%2 == 0 {
			queries = append(queries, []int64{1, 3 + nextRandom()%200})
		} else {
			i := nextRandom() % n
			queries = append(queries, []int64{2, i, nextRandom() % 2})
		}
	}
	return colors, queries
}

func main() {
	// 10 cases of 50000 tiles and 50000 queries, the constraints' most:
	// a nearly alternating circle, a count of groups of size 3 to 202 or
	// a recolouring on a coin flip; all drawn before any is answered
	type benchInput struct {
		colors  []int64
		queries [][]int64
	}
	cases := make([]benchInput, 10)
	for c := range cases {
		colors, queries := benchCase(50000, 50000)
		cases[c] = benchInput{colors, queries}
	}
	counts, total, check := int64(0), int64(0), int64(0)
	for _, in := range cases {
		for _, a := range numberOfAlternatingGroups(in.colors, in.queries) {
			counts++
			total += a
			check = (check*31 + a) % 1000000007
		}
	}
	fmt.Printf("10 cases of 50000 tiles and 50000 queries: %d counts, sum %d, checksum %d\n", counts, total, check)
}
