// Bench for LeetCode #3620: the star
// arm on 20 queries, each a DAG of n
// = 50000 nodes (the constraint
// ceiling) and m = 100000 edges (the
// constraint ceiling) generated in
// the loop from the LCG seeded 3620
// -- state = (state * 1103515245 +
// 12345) % 2147483648, draw = state /
// 65536 -- continuing across queries.
// A draw is only 15 bits, so node
// indices and costs use a wide draw,
// draw * 32768 + draw. Per query:
// each intermediate node is offline
// when draw % 10 == 0; the chain
// edges i -> i + 1 for i in 0..n-2
// with cost wide % 10^9; then random
// forward edges u -> v (u = wide % (n
// - 1), v = u + 1 + wide % (n - 1 -
// u), cost wide % 10^9) until there
// are 100000 edges. The budget is
// fixed at k = 10^12. Generation is
// inside the timed region for every
// implementation. The sink folds
// every answer as check = (check *
// 131 + ans) % 1000000007 (modulus
// added back for a -1 answer) and
// prints "20 cases: checksum N".

package main

import (
	"fmt"
	"sort"
)

func valid(edges [][3]int64, online []bool,
	k int64) bool {
	n := int64(len(online))
	if n < 2 || k < 0 || !online[0] ||
		!online[n-1] {
		return false
	}
	adj := make([][]int64, n)
	indeg := make([]int64, n)
	for _, e := range edges {
		u, v, c := e[0], e[1], e[2]
		if u < 0 || u >= n || v < 0 || v >= n ||
			u == v || c < 0 {
			return false
		}
		adj[u] = append(adj[u], v)
		indeg[v]++
	}
	stack := []int64{}
	for i := int64(0); i < n; i++ {
		if indeg[i] == 0 {
			stack = append(stack, i)
		}
	}
	seen := int64(0)
	for len(stack) > 0 {
		u := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		seen++
		for _, v := range adj[u] {
			indeg[v]--
			if indeg[v] == 0 {
				stack = append(stack, v)
			}
		}
	}
	return seen == n
}

type edge struct {
	to   int64
	cost int64
}

func feasible(adj [][]edge, topo []int64,
	x, k int64) bool {
	n := len(topo)
	inf := int64(4000000000000000000)
	dist := make([]int64, n)
	for i := range dist {
		dist[i] = inf
	}
	dist[0] = 0
	for _, u := range topo {
		if dist[u] <= k {
			for _, e := range adj[u] {
				if e.cost >= x &&
					e.cost <= k-dist[u] &&
					dist[u]+e.cost < dist[e.to] {
					dist[e.to] = dist[u] + e.cost
				}
			}
		}
	}
	return dist[n-1] <= k
}

func networkRecovery(edges [][3]int64,
	online []bool, k int64) int64 {
	if !valid(edges, online, k) {
		return -1
	}
	n := len(online)
	adj := make([][]edge, n)
	for _, e := range edges {
		u, v, c := e[0], e[1], e[2]
		uOK := u == 0 || online[u]
		vOK := int(v) == n-1 || online[v]
		if uOK && vOK {
			adj[u] = append(adj[u],
				edge{v, c})
		}
	}
	indeg := make([]int64, n)
	costs := []int64{}
	for u := 0; u < n; u++ {
		for _, e := range adj[u] {
			indeg[e.to]++
			costs = append(costs, e.cost)
		}
	}
	stack := []int64{}
	for i := 0; i < n; i++ {
		if indeg[i] == 0 {
			stack = append(stack, int64(i))
		}
	}
	topo := []int64{}
	for len(stack) > 0 {
		u := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		topo = append(topo, u)
		for _, e := range adj[u] {
			indeg[e.to]--
			if indeg[e.to] == 0 {
				stack = append(stack, e.to)
			}
		}
	}
	sort.Slice(costs, func(i, j int) bool {
		return costs[i] < costs[j]
	})
	uniq := costs[:0]
	for i, c := range costs {
		if i == 0 || c != costs[i-1] {
			uniq = append(uniq, c)
		}
	}
	costs = uniq
	lo := int64(0)
	hi := int64(len(costs)) - 1
	ans := int64(-1)
	for lo <= hi {
		mid := (lo + hi) / 2
		if feasible(adj, topo, costs[mid], k) {
			ans = costs[mid]
			lo = mid + 1
		} else {
			hi = mid - 1
		}
	}
	return ans
}

type lcg struct {
	seed int64
}

func (r *lcg) next() int64 {
	r.seed = (r.seed*1103515245 + 12345) %
		2147483648
	return r.seed / 65536
}

func (r *lcg) wide() int64 {
	return r.next()*32768 + r.next()
}

func main() {
	rng := &lcg{seed: 3620}
	check := int64(0)
	for q := 0; q < 20; q++ {
		online := []bool{true}
		for i := 1; i < 49999; i++ {
			online = append(online,
				rng.next()%10 != 0)
		}
		online = append(online, true)
		edges := [][3]int64{}
		for i := int64(0); i < 49999; i++ {
			c := rng.wide() % 1000000000
			edges = append(edges,
				[3]int64{i, i + 1, c})
		}
		for len(edges) < 100000 {
			u := rng.wide() % 49999
			v := u + 1 + rng.wide()%(49999-u)
			c := rng.wide() % 1000000000
			edges = append(edges,
				[3]int64{u, v, c})
		}
		ans := networkRecovery(edges, online,
			1000000000000)
		check = ((check*131+ans)%1000000007 +
			1000000007) % 1000000007
	}
	fmt.Printf("20 cases: checksum %d\n", check)
}
