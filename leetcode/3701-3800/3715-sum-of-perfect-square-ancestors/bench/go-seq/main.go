// Bench for LeetCode #3715: the star arm
// on 50 cases generated in the loop, each
// a 3000-node random recursive tree
// (parent of i drawn from 0..i, edge
// direction drawn) with values from a
// 20-value pool, from the LCG seeded
// 3715 (state = (state * 1103515245 +
// 12345) % 2147483648, draw = state /
// 65536), continuing across cases. Each
// case sieves smallest prime factors,
// reduces values to squarefree kernels
// and runs the iterative DFS path map;
// generation is inside the timed region
// for every implementation. The sink
// folds each answer with fold(check,
// ans) = (check * 131 + ans) %
// 1000000007 and prints "50 cases:
// checksum N".
// Untested: no Go toolchain here.

package main

import "fmt"

func sumOfAncestors(n int64, edges [][]int64, nums []int64) int64 {
	if n <= 1 || len(nums) == 0 {
		return 0
	}
	var maxv int64 = 1
	for _, x := range nums {
		if x > maxv {
			maxv = x
		}
	}
	spf := make([]int64, maxv+1)
	if maxv >= 1 {
		spf[1] = 1
	}
	for i := int64(2); i <= maxv; i++ {
		if spf[i] == 0 {
			spf[i] = i
			for j := i * i; j <= maxv; j += i {
				if spf[j] == 0 {
					spf[j] = i
				}
			}
		}
	}
	kernels := make([]int64, 0, len(nums))
	for _, x := range nums {
		rest := x
		var kernel int64 = 1
		for rest > 1 {
			p := spf[rest]
			if kernel%p == 0 {
				kernel /= p
			} else {
				kernel *= p
			}
			rest /= p
		}
		kernels = append(kernels, kernel)
	}
	adj := make([][]int64, n)
	for _, e := range edges {
		adj[e[0]] = append(adj[e[0]], e[1])
		adj[e[1]] = append(adj[e[1]], e[0])
	}
	counts := map[int64]int64{}
	type frame struct{ node, parent, stage int64 }
	stack := []frame{{0, -1, 0}}
	var ans int64 = 0
	for len(stack) > 0 {
		top := stack[len(stack)-1]
		stack = stack[:len(stack)-1]
		k := kernels[top.node]
		if top.stage == 1 {
			counts[k]--
		} else {
			ans += counts[k]
			counts[k]++
			stack = append(stack, frame{top.node, top.parent, 1})
			for _, v := range adj[top.node] {
				if v != top.parent {
					stack = append(stack, frame{v, top.node, 0})
				}
			}
		}
	}
	return ans
}

func main() {
	pool := []int64{1, 2, 3, 4, 6, 8, 9, 12, 16, 18, 25, 27, 32, 36, 49, 50, 72, 98, 100, 192}
	var seed int64 = 3715
	next := func() int64 {
		seed = (seed*1103515245 + 12345) % 2147483648
		return seed / 65536
	}
	var check int64 = 0
	for c := 0; c < 50; c++ {
		var edges [][]int64
		for i := int64(1); i < 3000; i++ {
			parent := next() % i
			if next()%2 == 0 {
				edges = append(edges, []int64{parent, i})
			} else {
				edges = append(edges, []int64{i, parent})
			}
		}
		var nums []int64
		for t := 0; t < 3000; t++ {
			nums = append(nums, pool[next()%int64(len(pool))])
		}
		check = (check*131 + sumOfAncestors(3000, edges, nums)) % 1000000007
	}
	fmt.Printf("50 cases: checksum %d\n", check)
}
