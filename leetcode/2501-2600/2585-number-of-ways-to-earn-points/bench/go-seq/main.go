// LeetCode #2585: Number of Ways to Earn Points -- the ★ arm in Go,
// benched: the same bounded knapsack and the same workload as ways.kara.
package main

import "fmt"

const mod = 1000000007

type kind struct{ count, marks int64 }

func waysToReachTarget(target int64, types []kind) int64 {
	ways := make([]int64, target+1)
	ways[0] = 1
	for _, k := range types {
		for t := target; t >= 1; t-- {
			for j := int64(1); j <= k.count && j*k.marks <= t; j++ {
				ways[t] = (ways[t] + ways[t-j*k.marks]) % mod
			}
		}
	}
	return ways[target]
}

var seed int64 = 2585

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func draw() kind {
	c := nextRandom()%50 + 1
	return kind{c, nextRandom()%50 + 1}
}

func main() {
	sets := make([][]kind, 4)
	for s := range sets {
		sets[s] = make([]kind, 50)
		for i := range sets[s] {
			sets[s][i] = draw()
		}
	}
	count := int64(len(sets))
	var check int64
	for pass := int64(0); pass < 10; pass++ {
		for s := range sets {
			at := nextRandom() % 50
			sets[s][at] = draw()
		}
		start := check % count
		for i := int64(0); i < count; i++ {
			target := nextRandom()%501 + 500
			check = (check*31 + waysToReachTarget(target, sets[(start+i)%count]) + pass) % 1000000007
		}
	}
	fmt.Printf("10 passes over 4 sets of 50 types, targets to 1000: checksum %d\n", check)
}
