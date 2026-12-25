// Bench for LeetCode #3590: the star arm on
// 10 cases of n = q = 20000, generated in
// the loop. For case c and node i >= 1,
// par[i] = ((i * 2654435761 + c * 40503) /
// 65536) % i -- a hash-shaped tree about 13
// deep on average, so the small-to-large
// merging moves sets through many levels --
// vals[i] = (i * 37 + c * 101) % 100001, and
// query i is [u, k] with u = (i * 104729 +
// c * 7919) % 20000 and k = 1 + (i * 31 + c)
// % 8. Generation is inside the timed region
// for every implementation. Go has no sorted
// set, so merging is over plain maps and the
// ascending order is materialized with
// sort.Slice only for nodes that carry
// queries. The sink folds every answer as
// check = (check * 131 + (got + 1) %
// 1000000007) % 1000000007 and prints "10
// cases: checksum N".

package main

import (
	"fmt"
	"sort"
)

func kthSmallestPathXorSum(par []int64, vals []int64, queries [][]int64) []int64 {
	n := len(par)
	ans := make([]int64, len(queries))
	for i := range ans {
		ans[i] = -1
	}
	if n == 0 {
		return ans
	}
	children := make([][]int, n)
	for i := 1; i < n; i++ {
		children[par[i]] = append(children[par[i]], i)
	}
	type queryAt struct {
		k  int64
		qi int
	}
	queriesAt := make([][]queryAt, n)
	for qi, query := range queries {
		queriesAt[query[0]] = append(queriesAt[query[0]], queryAt{query[1], qi})
	}
	pref := make([]int64, n)
	pref[0] = vals[0]
	order := make([]int, 0, n)
	stack := []int{0}
	for len(stack) > 0 {
		u := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		order = append(order, u)
		for _, child := range children[u] {
			pref[child] = pref[u] ^ vals[child]
			stack = append(stack, child)
		}
	}
	sets := make([]map[int64]struct{}, n)
	for oi := len(order) - 1; oi >= 0; oi-- {
		u := order[oi]
		big := -1
		bigSize := -1
		for _, child := range children[u] {
			if len(sets[child]) > bigSize {
				bigSize = len(sets[child])
				big = child
			}
		}
		var s map[int64]struct{}
		if big >= 0 {
			s = sets[big]
			sets[big] = nil
		} else {
			s = make(map[int64]struct{})
		}
		s[pref[u]] = struct{}{}
		for _, child := range children[u] {
			if child != big {
				for x := range sets[child] {
					s[x] = struct{}{}
				}
				sets[child] = nil
			}
		}
		sets[u] = s
		if len(queriesAt[u]) > 0 {
			ordered := make([]int64, 0, len(s))
			for x := range s {
				ordered = append(ordered, x)
			}
			sort.Slice(ordered, func(a, b int) bool {
				return ordered[a] < ordered[b]
			})
			for _, query := range queriesAt[u] {
				if query.k >= 1 && query.k <= int64(len(ordered)) {
					ans[query.qi] = ordered[query.k-1]
				}
			}
		}
	}
	return ans
}

func main() {
	var check int64
	for c := int64(0); c < 10; c++ {
		par := []int64{-1}
		vals := []int64{(c * 101) % 100001}
		for i := int64(1); i < 20000; i++ {
			par = append(par, ((i*2654435761+c*40503)/65536)%i)
			vals = append(vals, (i*37+c*101)%100001)
		}
		queries := make([][]int64, 0, 20000)
		for i := int64(0); i < 20000; i++ {
			queries = append(queries, []int64{
				(i*104729 + c*7919) % 20000,
				1 + (i*31+c)%8,
			})
		}
		ans := kthSmallestPathXorSum(par, vals, queries)
		for _, a := range ans {
			check = (check*131 + (a+1)%1000000007) % 1000000007
		}
	}
	fmt.Printf("10 cases: checksum %d\n", check)
}
