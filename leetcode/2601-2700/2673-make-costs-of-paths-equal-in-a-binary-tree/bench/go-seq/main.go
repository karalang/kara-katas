// LeetCode #2673: Make Costs of Paths Equal in a Binary Tree -- the ★ arm
// in Go, benched: from the last parent up to the root, the two children's
// heaviest paths are evened and the heavier added to the parent, the same
// workload as costs.kara.
package main

import "fmt"

func minIncrements(n int64, cost []int64) int64 {
	below := make([]int64, n)
	copy(below, cost)
	raised := int64(0)
	for i := n/2 - 1; i >= 0; i-- {
		left, right := below[2*i+1], below[2*i+2]
		if left > right {
			raised += left - right
			below[i] += left
		} else {
			raised += right - left
			below[i] += right
		}
	}
	return raised
}

func nextRandom(seed *int64) int64 {
	*seed = (*seed*1103515245 + 12345) % 2147483648
	return *seed / 65536
}

func place(seed *int64, n int64) int64 {
	a := nextRandom(seed)
	b := nextRandom(seed)
	return (a*32768 + b) % n
}

func main() {
	n := int64(1<<17 - 1)
	seed := int64(2673)
	cost := make([]int64, n)
	for i := range cost {
		cost[i] = 1 + place(&seed, 10000)
	}
	check := int64(0)
	for p := int64(0); p < 600; p++ {
		for k := 0; k < 1000; k++ {
			at := place(&seed, n)
			cost[at] = 1 + place(&seed, 10000)
		}
		answer := minIncrements(n, cost)
		check = (check*1009 + answer + p) % 1000000007
	}
	fmt.Printf("600 passes over %d nodes: checksum %d\n", n, check)
}
