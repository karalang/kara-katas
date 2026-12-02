// LeetCode #3109 bench -- the ★ arm: place by place, the unused
// values smaller than perm[i], counted with a Fenwick tree over the
// values, each weighted by (n - 1 - i)!.
package main

import "fmt"

const mod = 1000000007

func getPermutationIndex(perm []int64) int64 {
	n := len(perm)
	factorial := make([]int64, n+1)
	factorial[0] = 1
	for i := 1; i <= n; i++ {
		factorial[i] = factorial[i-1] * int64(i) % mod
	}
	tree := make([]int64, n+1)
	index := int64(0)
	for i, value := range perm {
		used := int64(0)
		for at := int(value) - 1; at > 0; at -= at & -at {
			used += tree[at]
		}
		smaller := value - 1 - used
		index = (index + smaller*factorial[n-1-i]) % mod
		for at := int(value); at <= n; at += at & -at {
			tree[at]++
		}
	}
	return index
}

var seed int64 = 3109

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func shuffled(n int) []int64 {
	perm := make([]int64, n)
	for i := range perm {
		perm[i] = int64(i + 1)
	}
	for i := n - 1; i > 0; i-- {
		high := nextRandom()
		low := nextRandom()
		j := (high*32768 + low) % int64(i+1)
		perm[i], perm[j] = perm[j], perm[i]
	}
	return perm
}

func main() {
	count, n := 8, 200000
	cases := make([][]int64, 0, count)
	for c := 0; c < count; c++ {
		cases = append(cases, shuffled(n))
	}
	check := int64(0)
	for _, perm := range cases {
		check = (check*31 + getPermutationIndex(perm)) % 1000000007
	}
	fmt.Printf("%d permutations of %d values: checksum %d\n", count, n, check)
}
