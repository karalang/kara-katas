// LeetCode #1766 bench -- Go: the star arm (per-value ancestor
// stacks over a DFS, coprime value lists precomputed once from
// the gcd) on 10 rounds of a 100000-node binary heap-shaped tree,
// values 1..50 from the LCG. Children are implicit in the heap
// shape (2i+1, 2i+2), so no edge list is built.
package main

import "fmt"

func gcd(a, b int64) int64 {
	if b == 0 {
		return a
	}
	return gcd(b, a%b)
}

func dfs(node int, depth int64, nums []int64, coprimes [][]int64,
	stacks [][]struct{ depth, node int64 }, ans []int64) {
	v := nums[node]
	var bestDepth int64 = -1
	var best int64 = -1
	for _, u := range coprimes[v] {
		stack := stacks[u]
		if len(stack) > 0 && stack[len(stack)-1].depth > bestDepth {
			bestDepth = stack[len(stack)-1].depth
			best = stack[len(stack)-1].node
		}
	}
	ans[node] = best
	stacks[v] = append(stacks[v], struct{ depth, node int64 }{depth, int64(node)})
	for k := 1; k < 3; k++ {
		child := 2*node + k
		if child < len(nums) {
			dfs(child, depth+1, nums, coprimes, stacks, ans)
		}
	}
	stacks[v] = stacks[v][:len(stacks[v])-1]
}

func main() {
	coprimes := make([][]int64, 51)
	for a := int64(0); a < 51; a++ {
		for b := int64(1); b < 51; b++ {
			if gcd(a, b) == 1 {
				coprimes[a] = append(coprimes[a], b)
			}
		}
	}
	var seed int64 = 1766
	var check int64
	for round := 0; round < 10; round++ {
		nums := make([]int64, 100000)
		for i := range nums {
			seed = (seed*1103515245 + 12345) % 2147483648
			nums[i] = 1 + (seed/65536)%50
		}
		ans := make([]int64, 100000)
		for i := range ans {
			ans[i] = -1
		}
		stacks := make([][]struct{ depth, node int64 }, 51)
		dfs(0, 0, nums, coprimes, stacks, ans)
		check = (check*131 + int64(len(ans)) + 2) % 1000000007
		for _, x := range ans {
			check = (check*131 + x + 2) % 1000000007
		}
	}
	fmt.Printf("10 rounds of 100000 nodes: checksum %d\n", check)
}
