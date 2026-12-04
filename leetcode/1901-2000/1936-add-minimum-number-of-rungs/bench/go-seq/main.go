// bench: LeetCode #1936 Add Minimum Number of Rungs, the ★ arm in Go. The
// same workload as add_rungs.kara.
package main

import "fmt"

func addRungs(rungs []int64, dist int64) int64 {
	var below, added int64
	for _, r := range rungs {
		added += (r - below - 1) / dist
		below = r
	}
	return added
}

var seed int64 = 1936

func nextRandom() int64 {
	seed = (seed*1103515245 + 12345) % 2147483648
	return seed / 65536
}

func main() {
	ladders := make([][]int64, 10)
	for l := range ladders {
		rungs := make([]int64, 0, 100000)
		var top int64
		for i := 0; i < 100000; i++ {
			top += 1 + nextRandom()%19999
			rungs = append(rungs, top)
		}
		ladders[l] = rungs
	}
	var check int64
	for call := 0; call < 1000; call++ {
		dist := 1 + check%10000
		check = (check*31 + addRungs(ladders[check%10], dist) + 1) % 1000000007
	}
	fmt.Printf("1000 calls: checksum %d\n", check)
}
