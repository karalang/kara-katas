// Bench for LeetCode #3600: the star
// arm on 80 cases generated in the
// loop. Each case has n = 600 nodes
// and m = 2400 edges drawn from the
// LCG seeded 3600 -- state = (state *
// 1103515245 + 12345) % 2147483648,
// draw = state / 65536 -- continuing
// across cases. First k is drawn
// uniform in 0..50. Then a chain of
// 599 edges (i, i + 1), each with
// strength 1 + draw % 100000 (so
// 1..32768, the draw range) and must
// with probability 1/8, which keeps
// the graph connected and the must
// edges acyclic. Then 1801 random
// optional edges: u uniform in
// 0..599, v = (u + 1 + draw % 599) %
// 600 so v != u, strength as above.
// Generation is inside the timed
// region for every implementation.
// The sink folds every answer as
// check = (check * 131 + ans + 2) %
// 1000000007 and prints "80 cases:
// checksum N".

package main

import "fmt"

func ufFind(parent []int64, x0 int64) int64 {
	x := x0
	for parent[x] != x {
		parent[x] = parent[parent[x]]
		x = parent[x]
	}
	return x
}

func ufUnion(parent []int64, a int64, b int64) bool {
	ra := ufFind(parent, a)
	rb := ufFind(parent, b)
	if ra == rb {
		return false
	}
	parent[ra] = rb
	return true
}

func starFeasible(n int64, edges [][4]int64,
	k int64, lim int64) bool {
	parent := make([]int64, n)
	for i := int64(0); i < n; i++ {
		parent[i] = i
	}
	var unions int64
	for _, e := range edges {
		if e[3] == 1 {
			if e[2] < lim {
				return false
			}
			if !ufUnion(parent, e[0], e[1]) {
				return false
			}
			unions++
		}
	}
	for _, e := range edges {
		if e[3] != 1 && e[2] >= lim {
			if ufUnion(parent, e[0], e[1]) {
				unions++
			}
		}
	}
	var used int64
	for _, e := range edges {
		if e[3] != 1 && e[2] < lim && 2*e[2] >= lim {
			if ufUnion(parent, e[0], e[1]) {
				unions++
				used++
				if used > k {
					return false
				}
			}
		}
	}
	return unions == n-1
}

func maxStability(n int64, edges [][4]int64,
	k int64) int64 {
	if n < 2 || k < 0 || len(edges) == 0 {
		return -1
	}
	hasMust := false
	var minMust int64
	var maxOpt int64
	for _, e := range edges {
		if e[3] == 1 {
			if !hasMust || e[2] < minMust {
				minMust = e[2]
			}
			hasMust = true
		} else if e[2] > maxOpt {
			maxOpt = e[2]
		}
	}
	hi := 2 * maxOpt
	if hasMust {
		hi = minMust
	}
	lo := int64(1)
	ans := int64(-1)
	for lo <= hi {
		mid := lo + (hi-lo)/2
		if starFeasible(n, edges, k, mid) {
			ans = mid
			lo = mid + 1
		} else {
			hi = mid - 1
		}
	}
	return ans
}

func nextRandom(state *int64) int64 {
	*state = (*state*1103515245 + 12345) % 2147483648
	return *state / 65536
}

func main() {
	n := int64(600)
	state := int64(3600)
	var check int64
	for c := 0; c < 80; c++ {
		k := nextRandom(&state) % 51
		edges := make([][4]int64, 0, 2400)
		for i := int64(0); i < 599; i++ {
			s := 1 + nextRandom(&state)%100000
			must := int64(0)
			if nextRandom(&state)%8 == 0 {
				must = 1
			}
			edges = append(edges, [4]int64{i, i + 1, s, must})
		}
		for e := 0; e < 1801; e++ {
			u := nextRandom(&state) % 600
			v := (u + 1 + nextRandom(&state)%599) % 600
			s := 1 + nextRandom(&state)%100000
			edges = append(edges, [4]int64{u, v, s, 0})
		}
		ans := maxStability(n, edges, k)
		check = (check*131 + ans + 2) % 1000000007
	}
	fmt.Printf("80 cases: checksum %d\n", check)
}
